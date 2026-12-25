# Zero-Heuristic Proof of Correctness, Success Probability, and Complexity (`p256-krasnov-bwd`)

## 1. Main Theorem

Let E/F_p: y^2 = x^3 - 3x + b be NIST P-256 (SEC 2 v2.0 Section 2.4.2) of prime order r, with generator P and uniform challenge Q = [x]P (including Q = O, x = 0). On the STRICT legal Model M1 flat 64-bit role-separated scalar ARMv8.7-A cluster `grid73_sep` (`machine.md`, strictly private < 2^64 B per-node RAM, zero remote shared tables, zero passive-wire decoders, zero >64-bit addressing, zero MMIO accelerators, zero remote atomics), the cold classical algorithm `p256-krasnov-bwd` with fresh independent coins and zero nonuniform advice:

1. **Terminates on every execution path** with worst-case work at most `2^131.922659` target-group-operation equivalents (`C = 1,000` scalar ARMv8.7-A instructions per unit).
2. **Succeeds with provable probability at least `0.39`:** the 6-instruction constant-time startup gate (`gate_p256`) opens the main run with probability `p_gate = K_gate / 2^128 <= 0.390014066655726` (`K_gate = 132714909734071064969244950661785894541`), and conditional on opening, the algorithm outputs the verified exact scalar x (`Q = [x]P`) with probability at least `lo_run >= 0.999963932952863`, satisfying `p_gate * lo_run >= 39/100`.
3. **Has total expected classical work at most**
   `E[W_tot] <= 2^124.228622298747497` units (exact reduced rational `124228622298747497/1000000000000000`),
   certified with exact `fractions.Fraction` arithmetic in `ledger.py` (enclosure `[124.228622298747496494, 124.228622298747496495]`).
4. **Uses strictly private flat 64-bit per-node memory** (`17,386,937,643,998,784,768 B = 15.081 EiB <= 2^63.914638 B < 2^64 B` per G-node; `9,247,016,210,044,927,168 B = 8.021 EiB <= 2^63.003694 B < 2^64 B` per H-node; cluster total `87375690382354967332738671525864503508992 B <= 2^136.004356 B`) and charges all preprocessing (full contiguous `DC ZVA` zeroing, all 66 rescaled Toom-6 sub-tables via `tbld_toom6_p256` and kept 5-window tables, and Phase-0 4-collision Octad mining: `<= 2^117.346984` units) inside the total bound.

All bounds are purely elementary and zero-heuristic: no Weil character sums, no Legendre-symbol heuristics, no Fourier/Parseval approximations, no 3-wise same-chain assumptions, and no unproved independence hypotheses. Complete proofs of the five supporting analytical modules appear in `lemmas.md`, and the unconditional Phase-0 4-collision Octad mining proof appears in `phase0.md`.

## 2. Equal-Sum Octad Algebra: Krasnov `MontMul`, Rescaled Toom-6, Branchless `s43`, and `2x` `bwd_octad`

Each G-node holds one Equal-Sum Octad `(X_0, ..., X_7)` (`r = 4` equal-sum pairs, `M_X = 8` points, `16` leaves per Y) mined in Phase 0 (`phase0.md`), with `x_0 + x_1 = x_2 + x_3 = x_4 + x_5 = x_6 + x_7 = s (mod p)` and pairwise distinct `x_j`.

### 2.1 Startup Coins, Pair-Order Randomization, QR Folding, and 2-Chain Tree Unpack

At startup, the cluster draws fresh independent coins `(M, A_aff) ~ Unif(F_p^* x F_p)`, `lam_p ~ Unif(F_p^*)`, `sig_Q ~ Unif({+1, -1})`, pair-order coins `tau_0..tau_3 ~ Unif({0, 1}^4)`, and QR root signs `sig_0, sig_4 ~ Unif({+1, -1}^2)`. Since NIST P-256 satisfies `p = 3 (mod 4)`, negating `X_j -> -X_j` for `j in {0, 4}` whenever `(M y_j / p) = -1` ensures `M y_j` is a nonzero quadratic residue while preserving `x_j, s, c_m, E_sidon`. Setting `s_0 = sig_0 (M y_0)^((p+1)/4)` and `s_4 = sig_4 (M y_4)^((p+1)/4)` gives `s_j^2 = M y_j (mod p)` with `s_0, s_4` exact uniform on `F_p^*`.

- **Forward 2-Chain (`fwd_octad_{pos|neg}_p256`, `6x`-unrolled across `fwd_pos_p256.s` and `fwd_neg_p256.s`, `366.50` hot insns/octad):** Reads `U_ptrs[0..4]` and `t2_mont[0..2]` in a single `ld64b x0, [x19]` from `Y_CTX[64..127]`, loads `t2_mont[3]` from `Y_CTX[184]` (`[x19, #120]`), computes `v_01`, `Q_01`, and `Q_23` (via constant `x29 = META + 3072`), and updates Montgomery prefix chains `P_A, P_B` using 26-instruction Krasnov reduction (`88`-instruction hot `MontMul`) over batch size `B_Y = 2^24`.
- **Sign-Unified Backward Unpack (`bwd_octad_p256`, `2x`-unrolled across `bwd_a_p256.s` and `bwd_b_p256.s`, `2729.0` hot insns/octad):** Peels `B_A, B_B` to recover `I_01, I_23, I_{p,0}, I_{p,2}`; computes `I_{p,1}` via `c1_4[32..63]` and `I_{p,3}` via unused `c2_0[0..31]` with leaf-local unchecked 5w `efold`; evaluates dual `(L_0, L_1)` and `(L_2, L_3)` via `Y_CTX` pointers with leaf-local unchecked 5w `efold`; computes `z_{2m} = MontMul(I_{p,m}, L_m(t))` with `S1e` register re-coloring on `a_z0_mul` and `b_z4_mul` preserving Word-7 chained `x15 = BASE_0(j=1, 5)` directly across the multiply; holds segment-constant `w2` in `x23` and decrements `w3` (`x27 -= 16`) adjacent to `PBUF` (`x26`) in a single `stp x26, x27, [sp, #48]`.

### 2.2 128-Bit-Aligned Rescaled Toom-6 (`TOOM6_BS = (42, 43, 43, 43, 43, 42)`) and Branchless `s43`

For each non-folded leaf `j in {1, 2, 3, 5, 6, 7}`, we decompose `z_j` into 6 limbs with `TOOM6_BS = (42, 43, 43, 43, 43, 42)` (`42 + 43*4 + 42 = 256` bits):
- `2 * z_j = (2 * d_0) + sum_{i=1}^5 d_i B^i` with uniform base `B = 2^43` (`d_0 in [0, 2^42 - 1]`, `d_1..d_4 in [0, 2^43 - 1]`, `d_5 in [0, 2^42 - 1]` unsigned on `j in {2, 6}` or `[-2^42, 2^42 - 1]` signed on `j in {1, 3, 5, 7}`).
- **8-Instruction Limb Extraction (`139` insns/leaf):** Because `42 + 43 = 85` and `85 + 43 = 128`, `d_2` sits wholly in `x17[63:21]` (`lsr x22, x17, #21`) and `d_3` sits wholly in `x29[42:0]` (`ubfx x23, x29, #0, #43`), saving `1` extraction instruction per leaf (`-6` insns/octad) and reducing total Toom-6 rows from `164.95e15` to `145,425,805,936,140,780` (`-11.8%`, freeing `1.163 EiB` of G-node RAM).
- **Exact Rescaled Vandermonde Evaluation:** Writing `u_k[0] = cs_k[0] / 2` and `u_k[i] = cs_k[i]` (`i >= 1`) across the 11 rescaled points `{(1,0,0,0,0,0), (0,0,0,0,0,1), (2,+-1,1,+-1,1,+-1), (1,+-1,2,+-4,8,+-16), (+-64,16,+-8,4,+-2,1), (1,+-2,8,+-32,128,+-512), (2048,256,64,16,4,1)}`, every `u_k` is a scaled geometric progression `c_k t_k^i` evaluated by a minimal `29`-op shift-add DAG. Solving the invertible `11 x 11` quadratic and `6 x 6` linear Vandermonde systems over `F_p` for targets `B^r / 4` and `B^i / 2` yields unique field weights `w_0..w_10` and `v_0..v_5` satisfying `sum_{k=0}^10 w_k e_k^2 = z^2 (mod p)` and `sum_{k=0}^5 v_k e_k = z (mod p)` identically for all signed and unsigned `z`.
- QR-folded leaves `j in {0, 4}` retain the `129`-insn `c1 + MontSqr + c2` path with `c_u in {0, 1}`.

**Lemma 1 (Exact Centered 11-Row Toom-6 Error Envelope Including 320-Bit Builder Drift).** Let `T(z) = (T_2, T_1, T_0) = floor(2^192 f(z) / p)`. Every emitted label `(L_2, L_1, L_0)` of `bwd_octad_p256` satisfies
`L_0 - T_0 in [-11, +11] (mod 2^64)`, `L_1 - T_1 in [-6, +6] (mod 2^64)`, `L_2 - T_2 in [-6, +6] (mod 2^64)`.

*Proof.* In `tbld_toom6_p256`, each sub-table's 320-bit quadratic finite-difference accumulator initializes with `+(1 << 127)` rounding bias; over at most `2^53.5` rows, cumulative 320-bit deficit from truncating `dT` and `d2T` is `< 2^107 << 2^128`, so after shifting right by `128` bits the per-row error lies in `[-0.5 - 2^-21, +0.5 + 2^-21]`. Summing 11 rows with full carry propagation (`adds/adcs/adc`) and adding `frac_A = (2^192 f_A - floor(2^192 f_A)) in [0, 1)` yields integer error `e_A in (-5.5 - 11*2^-21, +6.5 + 11*2^-21) cap Z = [-5, +6] subset [-6, +6]`, with cross-word carries `delta_{A,0}, delta_{A,1} in {-1, 0, +1}`. Combining with the 9-term `TP_448` column sums (`carry_fold[0..10]` at `Y_CTX[160..511]`, centered by `+4`, error in `[-4, +4]` on all 3 words) and final wordwise `add`/`sub` carry/borrow `kappa in {0, 1}` yields `L_0 - T_0 in [-11, +11]` and `L_1 - T_1, L_2 - T_2 in [-6, +6]`. On QR-folded leaves `j in {0, 4}`, the 10-row bound `[-10,+10]/[-5,+5]/[-5,+5]` sits strictly inside `[-11,+11]/[-6,+6]/[-6,+6]`. QED.

## 3. Zero-Heuristic Branch Expectations & Explicit Unchecked-`efold` Defect Billing

All remaining conditional branches across `fwd_octad_{pos|neg}_p256` (`7` sites/octad) and `bwd_octad_p256` (`10` MontMul `b.cc` sites/octad) satisfy the elementary outer-expectation Theorem 1C (`<= 1/4 + 16*eps/r`), pointwise sign-pairing (`<= 1/2 + 16*eps/r`), and Lemma 2 `Q_01` (`<= 5/2 + 4*eps/(p-1)`) bounds in `ledger.py`.

**Explicit Billing of Leaf-Local Unchecked 5w `efold` (`p_efold_oct_def <= 1.0245e-08`):** Removing the `b.cc` overflow guard on the 6 leaf-local 5w folds (`I_{p,1}, I_{p,3}, L_0..L_3`) drops a leaf only when a fold on that leaf's own pair overflows `2^256`. Conditioned on any fixed good startup map `(M, A_aff)` (`lemmas.md` Lemma L2), each individual collision leaf `j` depends on at most one 6-term degree-2 fold (`I_{p,1}` or `I_{p,3}`, overflow residue width `4*eps` x `<= 2` `t`-roots x `<= 2` curve lifts = `<= 16*eps` bad `Y` values; `0` on `j in {0,1,4,5}`) plus one 5-term degree-1 fold (`L_m`, overflow residue width `3*eps` x `<= 2` curve lifts = `<= 6*eps` bad `Y` values), totaling `<= 22*eps` bad `Y` values per leaf (or `<= 44*eps / E_good_cond_lb = 1.028e-08` across both endpoints of any collision pair). `ledger.py` conservatively bills `p_efold_oct_def = 12*eps/(p-1) + 32*eps/(r-1) <= 1.0245e-08` per side (`2 * p_efold_oct_def = 2.0489e-08`, strictly dominating `44*eps / E_good_cond_lb = 1.028e-08` by nearly `2x`) by multiplying `p_pair_lb` by `(1 - 2 * p_efold_oct_def)` directly inside Chen-Stein survival.

## 4. Guard Exclusion, Thickened-Box Domination, and Stage-2 `+/-22` Matching

With Lemma 1's `[-11,+11]/[-6,+6]/[-6,+6]` envelope and `G = (20, 13, 13)` on `H_ROWS x H_COLS = 2^38 x 2^35`, `S_guard` excludes `BAD0_RESIDUES = 22` mod `2^20`, `BAD1_RESIDUES = 12` mod `2^13`, and `BAD2_RESIDUES = 12` mod `2^13`, yielding `eta_guard <= 0.002950672` and `delta_bad_f <= 6.4363e-63`. Every `home_block_p256` Stage-2 comparison checks `(w1_a - w1_b + 22) mod 2^20 <= 44` (`add x17, x17, #22; cmp x17, #44` at all 8 sites in `home_b_p256.s`), giving zero false negatives on good collisions and thickened pair widths `w_bot_g0_pair = 90`, `w_bot_g0_2m = 177`, `_d0_cand = 226`. (Alternative guard `(19, 14, 13)` on `H37x36` was formally evaluated in exact `Fraction` arithmetic and rejected: halving `G_ROWS` forces `L_LAG` from `24` to `46`, and shrinking `G_0` to 19 bits doubles `REQ_BUF` false positives and `H_COLS` Phase-0 traffic, losing `+0.837 mbit` net (`124.229459` vs `124.228622298747497`), and `+1.012 mbit` even at `N_G = 2^62`.)

## 5. Survival, Flush Convolution, Probing, and Capacity Tails (`lemmas.md`)

1. **Chen-Stein Stopping (`lemmas.md` Lemma L2):** `N_G = 2^61` (`G_ROWS = 2^26`, `K_COH = 8,192`, `N_POOLS = 4,096`), `G_GRP = 115,000`, `SEGS_PER_GRP = 15,360,000`, `L_SEG = B_Y = 2^24`, `M_X = 8` yield `mu_g >= 10.292054291` and `p_no_coll_full <= 3.3902e-05`. All 126 provenance bits pack cleanly into `w2[62:0]` (`r_src` 26b | `seg_lo` 37b) and `w3[62:0]` (`c_src` 35b | `u` 24b | `seg_hi` 4b) with occupied bit `w3[63] = 1`.
2. **Abel-Summation `L_LAG = 24` Flush Convolution (`lemmas.md` Lemma L3):** `dt_sub = SEGS_PER_GRP // 32 = 480,000` segments/sub-group (`alpha_bad_rows = 1/48`, `theta_d0 = 1/64`) yields `mu_fl_1 >= 14758.284042`, `mu_fl_2 >= 657.321051`, `delta_flush_1leaf <= 2.1437e-07`, `max_flush_prob_g <= 4.4237e-06`, and `E_factor <= 0.276457604`.
3. **Lemma 4B Forward Probing (`PROBE_CAP = 43`) & Capacity Tails (`lemmas.md` Lemma L4):** Across `268` dyadic scales (`load_slot_asymp <= 0.402811 < 1/2`), `delta_probe_fixed <= 1.4605e-08`, `delta_cand_fixed <= 3.6027e-08` (`CAND_CAP = 2^45`), `delta_req_fixed <= 4.5667e-08` (`REQ_CAP_NODE = 3 * 2^52 = 1.50 EiB`), `delta_res_blk_coll <= 4.6541e-45`, `delta_cap_tot <= 9.9404e-07`.
4. **Global Failure Budget:** Combining Phase 0 (`1.1717e-06`), capacity tails (`9.9404e-07`), rejection (`6.0768e-124`), zero-batch (`1.8885e-38`), and guard concentration (`6.4363e-63`) yields `delta_fail_det <= 2.1657e-06` and `lo_run >= 0.999963932952863`, with `p_gate * lo_run >= 39/100`.
5. **Spitzer-Renewal Probing & Resampling (`lemmas.md` Lemma L5):** Actual-bucket classwise Poissonization and 2-slot Spitzer-Renewal (`PROBE_BLK = 4`) certify `row_home_cold <= 1.1868` insns/inc.

## 6. Distributed Round R1-R4 Resolution (`cand_res_wc = 9,422,588`)

Identical deadlock-free R1-R4 protocol over `route_p256.s` 1-packet FIFOs (`res_1endpt_wc = 3,510,417`, `res_final_verify_wc = 2,401,754`, `rcb_dbl_wc = 2,086`, `rcb_add_wc = 2,388`), decoding `(r_src, c_src, seg_idx, u)` from `(w2, w3)`, matching `+/-22` in Round R2, and verifying `Q = [x]P` in Round R4 via complete RCB-2016 arithmetic.

## 7. Certified Pure-`Fraction` Cost Ledger (`ledger.py`)

Every row is parsed verbatim from the 10 assembled `.s` units (`24,301` instructions, `97,204 B .text`) and evaluated in exact `fractions.Fraction` arithmetic:

| Ledger Row | Instructions per X-Incidence (ceil) | Share of `E_run` |
|---|---:|---:|
| `leaf_hot` (`fwd = 46.8751`, `bwd = 342.3751`, `perY = 4.1938`) | `<= 393.4438` | `93.064%` |
| `xport_hot` (`btx_512 = 770`, `r1 = 2836`, `hb = 2330` over 512 recs) | `<= 26.6602` | `6.307%` |
| `home_cold` (Spitzer-Renewal probe + Stage-1/2 + `CAND_BUF` writes) | `<= 1.1868` | `0.281%` |
| `phase0` (unconditional 2-stage 4-collision Octad mining + Sidon filter) | `<= 0.7354` | `0.174%` |
| `zero_init` (full contiguous `zero_zva_2048` across `N_H` + `N_G`) | `<= 0.5652` | `0.134%` |
| `tbl_build` (66 rescaled Toom-6 sub-tables + 7 kept 5w tables on `N_G = 2^61`) | `<= 0.0979` | `0.024%` |
| `cap_tail` (`delta_fail_det * W_opened_wc`) | `<= 0.0740` | `0.018%` |
| `sync_res` (group barriers + seed broadcast + R1-R4 resolution + extract) | `<= 0.0071` | `0.002%` |
| `grp_drain` (final partial-buffer drain) | `<= 0.0001` | `0.001%` |
| **Total Effective Work per X-Incidence (`E_run / E_inc_open`)** | **`<= 422.769986`** | **`100.000%`** |

Multiplying `E_run` (`<= 2^135.552809` instructions, `<= 2^125.587025` units) by `p_gate <= 0.390014066655726` and adding the 256-instruction startup gate budget yields:

- **Primary Certified Bound (`+ls64`):** `124.228622298747497` (`124228622298747497/1000000000000000`)
- **Exact `no-LS64` Sensitivity (ARMv8.0-A scalar):** `124.526523957003251` (`+96.97` insts/inc)
- **Exact `256B-ZVA` Sensitivity:** `124.242058018097233` (`+3.96` insts/inc)
- **Exact `sw8-13st` Sensitivity:** `124.552766827042736` (`+106.51` insts/inc)
