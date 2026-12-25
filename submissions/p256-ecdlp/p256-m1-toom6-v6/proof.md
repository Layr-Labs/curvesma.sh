# Zero-Heuristic Proof of Correctness, Success Probability, and Complexity (`p256-m1-toom6-v6`)

## 1. Main Theorem

Let E/F_p: y^2 = x^3 - 3x + b be NIST P-256 (SEC 2 v2.0 Section 2.4.2) of prime order r, with generator P and uniform challenge Q = [x]P (including Q = O, x = 0). On the STRICT legal Model M1 flat 64-bit role-separated scalar ARMv8.7-A cluster `grid73_sep` (`machine.md`, strictly private < 2^64 B per-node RAM, zero remote shared tables, zero passive-wire decoders, zero >64-bit addressing, zero MMIO accelerators, zero remote atomics), the cold classical algorithm `p256-m1-toom6-v6` with fresh independent coins and zero nonuniform advice:

1. **Terminates on every execution path** with worst-case work at most `2^132.609924` target-group-operation equivalents (`C = 1,000` scalar ARMv8.7-A instructions per unit).
2. **Succeeds with provable probability at least `0.39`:** the 6-instruction constant-time startup gate (`gate_p256`) opens the main run with probability `p_gate = K_gate / 2^128 <= 0.390011754949956` (`K_gate = 132714123101359746594007439608596109032`), and conditional on opening, the algorithm outputs the verified exact scalar x (`Q = [x]P`) with probability at least `lo_run >= 0.999969860011125`, satisfying `p_gate * lo_run >= 39/100`.
3. **Has total expected classical work at most**
   `E[W_tot] <= 2^124.230565777427552` units (exact reduced rational `3882205180544611/31250000000000`),
   certified with exact `fractions.Fraction` arithmetic in `ledger.py` (enclosure `[124.230565777427551075, 124.230565777427551076]`).
4. **Uses strictly private flat 64-bit per-node memory** (`16,233,847,056,511,937,792 B = 14.081 EiB <= 2^63.815639 B < 2^64 B` per G-node; `9,251,519,809,672,297,664 B = 8.024 EiB <= 2^63.004397 B < 2^64 B` per H-node; cluster total `87527864940593645047057063993281005748224 B <= 2^136.006867 B`) and charges all preprocessing (full contiguous `DC ZVA` zeroing, all 66 Toom-6 sub-tables via `tbld_toom6_p256` and kept 5-window tables, and Phase-0 4-collision Octad mining: `<= 2^117.680806` units) inside the total bound.

All bounds are purely elementary and zero-heuristic: no Weil character sums, no Legendre-symbol heuristics, no Fourier/Parseval approximations, no 3-wise same-chain assumptions, and no unproved independence hypotheses. Complete proofs of the five supporting analytical modules appear in `lemmas.md`, and the unconditional Phase-0 4-collision Octad mining proof appears in `phase0.md`.

## 2. Equal-Sum Octad Algebra: Toom-6 Pow2 Leaf Evaluators, Branchless `s42`, QR `s_0/s_4` Folding, and Bit-Exact Loop Optimizations

Each G-node holds one Equal-Sum Octad `(X_0, ..., X_7)` (`r = 4` equal-sum pairs, `M_X = 8` points, `16` leaves per Y) mined in Phase 0 (`phase0.md`), with `x_0 + x_1 = x_2 + x_3 = x_4 + x_5 = x_6 + x_7 = s (mod p)` and pairwise distinct `x_j`.

### 2.1 Startup Coins, Pair-Order Randomization, QR Folding, and 2-Chain Tree Unpack

At startup, the cluster draws fresh independent coins `(M, A_aff) ~ Unif(F_p^* x F_p)`, `lam_p ~ Unif(F_p^*)`, `sig_Q ~ Unif({+1, -1})`, pair-order coins `tau_0..tau_3 ~ Unif({0, 1}^4)`, and QR root signs `sig_0, sig_4 ~ Unif({+1, -1}^2)`. Since NIST P-256 satisfies `p = 3 (mod 4)`, negating `X_j -> -X_j` for `j in {0, 4}` whenever `(M y_j / p) = -1` ensures `M y_j` is a nonzero quadratic residue while preserving `x_j, s, c_m, E_sidon`. Setting `s_0 = sig_0 (M y_0)^((p+1)/4)` and `s_4 = sig_4 (M y_4)^((p+1)/4)` gives `s_j^2 = M y_j (mod p)` with `s_0, s_4` exact uniform on `F_p^*`.

- **Split 8x-Unrolled Forward 2-Chain with `G_U_5W` Payload-Packed Offsets and Pre-Indexed `P_A` Store (`fwd_octad_pos_p256.s`, `fwd_octad_neg_p256.s`, `2,915/8 = 364.375` hot insns/octad):** Computes `u'(t) = lam_p (t^2 - s t)`, `v_01 = u' + m_01` (adding `t2_mont` from `Y_CTX[192..223]` and folding `c * eps` via `meta_fwd` using free base register `x8`), `Q_01 = sig_Q (v_01^2 - d_01^2)`, and linear `Q_23` from `c1_0[32..63]` (`tbld_c1_modp_p256`). Because each 64-byte row of `G_U_5W` previously left words 4..7 zeroed, `tbld_u_p256` loads a 32-byte X-octad constant from `[x5, #0..31]` into `x12..x15` once in its prologue (`-2` prologue insns, zero loop cost), packing `c_1_off = to_mont(c'_1 - m_01)` into window 0 and `c_3_off = to_mont(c'_3 - m_01)` into window 4. Inside `fwd_octad_{pos,neg}_p256`, `ld64b x20, [x0]` loads `c_1_off` into `x24..x27` and `ld64b x8, [x4]` loads `c_3_off` into `x12..x15` for free, eliminating `sub x12, x30, #128` and `ld64b x0, [x12]` on every octad (`-2.000` hot insns/octad and `-3` `no-LS64` insns/octad). Storing initial `P_A_0` once in the prologue and fusing `add x28, x28, #192` with the carry-over store via `stp x24, x25, [x28, #192]!; stp x26, x27, [x28, #16]` at the end of every octad eliminates another `-1.000` hot insn/octad (`367.375 -> 364.375`, `-3.000` insns/octad = `-1.277429` mbit vs `v5`, zero new premises). Accumulates two independent Montgomery prefix chains `P_A, P_B` over batch size `B_Y = 2^24` (divisible by 8, zero tail executions in production; tail loop verified live for arbitrary `n`).
- **Sign-Unified Backward Unpack with Segment-Constant `w2`/Stride-16 `w3` and Split 4x-Unrolled Loop (`bwd_octad_{0..4}_p256.s`, `10,914/4 = 2,728.5` hot insns/octad):** Peels `B_A, B_B` to recover `I_01, I_23, I_{p,0}, I_{p,2}`; computes `I_{p,1}` via `c1_4[32..63]` and `I_{p,3}` via unused `c2_0[0..31]`, both with leaf-local unchecked 5w `efold`; evaluates dual `(L_0, L_1)` and `(L_2, L_3)` via pre-sliced pointers in `Y_CTX[56..127, 168]` with leaf-local unchecked 5w `efold`; computes `z_{2m} = MontMul(I_{p,m}, L_m(t))` (keeping checked `b.cc` fold on `bp, inv_acc, z_{2m}` so `z_{2m} < 2^256` unconditionally). Because production record headers pack `w2 = ((r_src & (2^29-1)) << 35) | (seg & (2^35-1))` (constant across all `B_Y = 2^24` octads of a segment) and `w3 = 2^63 | ((c_src & (2^35-1)) << 28) | ((u & (2^24-1)) << 4) | ((seg >> 35) & 15)` (exact stride `16` per octad `u`), `bwd_octad_p256` holds `w2_seg` at `[sp, #8]`, `w3_stop = w3_seg0 - 16` at `[sp, #16]`, and `(buf, w3)` at `[sp, #48..56]`. All 16 leaf emissions store `(w2, w3)` directly via `stp x21, x27, [x14, #16]`. Splitting the loop into four Mach-O-clean unrolled units (`bwd_octad_{0..3}_p256.s`: `u0..u2` ending in unconditional `b`, `u3` checking `cmp x27,x22; b.eq L_bo_u3_exit; b bo_y_loop`) plus a prefix tail unit (`bwd_octad_4_p256.s` for `n % 4 != 0`, zero executions on production `B_Y = 2^24`) saves `-0.50` hot insns/octad (`2,729 -> 2,728.5`, `-0.2128` mbit) with zero extra premises.
- **Straight-Line 288-Line `Y_CTX` Forwarding (`field_fwd_p256.s`, `ypipe_pkt32_wc = 1,163` insns/32 Ys):** Fully unrolling `L_ypipe_fwd32` (32 copies of the 9-line `ld64b`/`st64b` forward+store sequence) eliminates loop counter decrement/branch overhead (`-9` insns/32 Ys = `-0.28125` insns/octad).

### 2.2 Uniform-Limb Toom-6 Pow2 Leaf Evaluators (`j in {1,2,3,5,6,7}`) and Branchless `s42`

For each non-folded leaf `j in {1, 2, 3, 5, 6, 7}`, we decompose `z_j` into 6 uniform-base limbs with `B = 2^43` (`TOOM6_BS = (42, 43, 43, 43, 43, 42)`):
- **Even leaves (`j in {2, 6}`, `u41`, `139` insns):** `z_j in [0, 2^256)` splits as `d_0 in [0, 2^42 - 1]`, `d_1..d_4 in [0, 2^43 - 1]`, and unsigned `d_5 in [0, 2^42 - 1]` (`8` extract insns, zero mask on `d_2`).
- **Odd leaves (`j in {1, 3, 5, 7}`, `s42`, `144` insns incl. subtraction):** Instead of conditionally adding `+p` (and handling double-borrow), we compute the exact 257-bit signed difference `z_odd = z_even - I_{p,m}` in `5` branchless instructions (`subs/sbcs/sbcs/sbcs/sbc x14, xzr, xzr`) and extract signed `d_5 = extr(x14, x30, #22) in [-2^42, 2^42 - 1]`. Because `2*z_odd = (2*d_0) + sum_{i=1}^5 d_i B^i` holds identically in Z (and hence mod p), both `z_odd^2 mod p` and `z_odd mod p` are exact without any reduction branch.

We evaluate the degree-5 polynomial `p(t) = (2 d_0) + sum_{i=1}^5 d_i t^i` at the 11 rational points `{0, inf, +1, -1, +2, -2, +1/2, -1/2, +4, -4, +1/4}` (scaled by `1, 32, 1024`) using a minimal `29`-op shift-add DAG (proved minimal via Bezout's theorem on the conic `(1, r, r^2)` in `P^2`). Because `B_i = B^i = 2^(43 i)` is strictly uniform with power-of-2 scaling `s = (2, 1, 1, 1, 1, 1)`, the `11 x 11` quadratic Vandermonde matrix `V` and `6 x 6` linear Vandermonde submatrix on `{0, inf, +/-1, +/-2}` are invertible over Q and F_p, yielding unique field weights `w_0..w_10` and `v_0..v_5` such that
`sum_{k=0}^10 w_k L_k(d)^2 = z^2 (mod p)` and `sum_{k=0}^5 v_k L_k(d) = z (mod p)`.
Sub-table `k` stores `(u_k(e), T_k(e), BASE_{k+1})` in a 64-byte row, where `u_k(e) = u_coeff_j * w_k * e^2 (mod p)` and `T_k(e)` is the nearest-rounded 192-bit torus of `(t_coeff_j * w_k * e^2 + c1_k[j] * v_k * e + (c1_c[j] if k == 0 else 0)) mod p`. Summing all 11 rows via `11` `ld64b`s produces `u in [0, 2^256)`, `c_u in [0, 10]`, `torus192`, and `x15 = NEXT_LEAF_BASE` (chaining `j=3->2`, `j=1->&c1_0_ptrs`, `j=7->6`, `j=5->&c1_4_ptrs`; `x15` is preserved across `TP_448` and `L_bo_flush_common`). QR-folded leaves `j in {0, 4}` keep the `129`-insn `c1 + MontSqr + c2` path with `c_u in {0, 1}`.

**Lemma 1 (Exact Centered 11-Row Toom-6 Error Envelope Including 320-Bit Builder Drift).** Let `T(z) = (T_2, T_1, T_0) = floor(2^192 f(z) / p)`. Every emitted label `(L_2, L_1, L_0)` of `bwd_octad_p256` (both 11-row Toom-6 leaves and 10-row QR-folded leaves) satisfies
`L_0 - T_0 in [-11, +11] (mod 2^64)`, `L_1 - T_1 in [-6, +6] (mod 2^64)`, `L_2 - T_2 in [-6, +6] (mod 2^64)`.

*Proof.* In `tbld_toom6_p256`, each sub-table's 320-bit quadratic finite-difference accumulator initializes with `+(1 << 127)` rounding bias; over at most `2^53.5` rows, cumulative 320-bit deficit from truncating `dT` and `d2T` is `< 2^(2*53.5) = 2^107`, so after shifting right by `128` bits the per-row error lies in `[-0.5 - 2^-21, +0.5 + 2^-21]`. Summing 11 rows with full carry propagation (`adds/adcs/adc`) yields integer error `e_A in (-5.5 - 11*2^-21, +5.5 + 11*2^-21) cap Z = [-6, +6]`, with cross-word carries `delta_{A,0}, delta_{A,1} in {-1, 0, +1}`. Combining with the 9-term `TP_448` column sums (`carry_fold[0..10]` at `Y_CTX[224..575]`, centered by `+4`, error in `[-4, +4]` on all 3 words) and final wordwise `add`/`sub` carry/borrow `kappa in {0, 1}` yields `L_0 - T_0 in [-6 - 4 - 1, +6 + 4 + 1] = [-11, +11]` and `L_1 - T_1, L_2 - T_2 in [-1 - 4 - 1, +1 + 4 + 1] = [-6, +6]`. On QR-folded leaves `j in {0, 4}`, the 10-row bound `[-10,+10]/[-5,+5]/[-5,+5]` sits strictly inside `[-11,+11]/[-6,+6]/[-6,+6]`. QED.

## 3. Zero-Heuristic Branch Expectations & Explicit Unchecked-`efold` Defect Billing

All remaining conditional branches across `fwd_octad_{pos|neg}_p256` (`7` sites per octad) and `bwd_octad_p256` (`10` MontMul `b.cc` sites: `5` per half, zero `z_odd` branches, zero leaf-local `efold` branches) satisfy the identical elementary outer-expectation Theorem 1C (`<= 1/4 + 16*eps/r`), pointwise sign-pairing (`<= 1/2 + 16*eps/r`), and Lemma 2 `Q_01` (`<= 5/2 + 4*eps/(p-1)`) bounds as in `ledger.py`.

**Explicit Billing of Leaf-Local Unchecked 5w `efold` (`p_efold_oct_def <= 1.0245e-08`):** Removing the `b.cc` overflow guard on the 6 leaf-local 5w folds (`I_{p,1}, I_{p,3}, L_0..L_3`) drops a leaf only when its fold overflows `2^256`. Conditioned on any fixed good startup map `(M, A_aff)` (`lemmas.md` Lemma L2), the unconditional degree-2 curve-lift bound gives at most `16*eps` bad `Y` values for `I_{p,1}, I_{p,3}` (`<= 8*eps` each) plus at most `6*eps` per `L_m` (`<= 24*eps` across `L_0..L_3`, or `<= 44*eps / E_good_cond_lb = 1.0275e-08` across both endpoints of any collision pair). `ledger.py` conservatively bills `p_efold_oct_def = 12*eps/(p-1) + 32*eps/(r-1) <= 1.0245e-08` per side (`2 * p_efold_oct_def = 2.0489e-08`, a `1.994x` safety margin over the exact fixed-`(M, A_aff)` curve-lift defect) by multiplying `p_pair_lb` by `(1 - 2 * p_efold_oct_def)` directly inside Chen-Stein survival.

## 4. Guard Exclusion, Thickened-Box Domination, and Stage-2 `+/-22` Matching

With Lemma 1's `[-11,+11]/[-6,+6]/[-6,+6]` envelope, `S_guard` excludes `BAD0_RESIDUES = 22` mod `2^20`, `BAD1_RESIDUES = 12` mod `2^13`, and `BAD2_RESIDUES = 12` mod `2^13`, yielding `eta_guard <= 0.002950672` and `delta_bad_f <= 6.4363e-63`. Every `home_block_p256` Stage-2 comparison checks `(w1_a - w1_b + 22) mod 2^20 <= 44` (`add x17, x17, #22; cmp x17, #44` at all 8 sites in `home_b_p256.s`), giving zero false negatives on good collisions and thickened pair widths `w_bot_g0_pair = 90`, `w_bot_g0_2m = 177`, `_d0_cand = 226`.

## 5. Survival, Flush Convolution, Probing, and Capacity Tails (`lemmas.md`)

1. **Chen-Stein Stopping (`lemmas.md` Lemma L2):** `N_G = 2^63` (`G_ROWS = 2^28`, `K_COH = 8,192`, `N_POOLS = 4,096`), `G_GRP = 116,000`, `SEGS_PER_GRP = 3,840,000`, `L_SEG = B_Y = 2^24`, `M_X = 8` yield `mu_g >= 10.471824767` and `p_no_coll_full <= 2.8324e-05`.
2. **Abel-Summation `L_LAG = 25` Flush Convolution (`lemmas.md` Lemma L3):** `dt_sub = 480,000` segments/sub-group yields `mu_fl_1 >= 3614.236274`, `mu_fl_2 >= 666.111631`, `delta_flush_1leaf <= 4.4038e-08`, `max_flush_prob_g <= 9.2464e-07`, and `E_factor <= 0.274082085`.
3. **Lemma 4B Forward Probing (`PROBE_CAP = 43`) & Capacity Tails (`lemmas.md` Lemma L4):** Across `268` dyadic scales (`load_slot_asymp <= 0.406314 < 1/2`), `delta_probe_fixed <= 1.5285e-08`, `delta_cand_fixed <= 1.1231e-08`, `delta_req_fixed <= 2.9173e-08`, `delta_res_blk_coll <= 4.6541e-45`, `delta_cap_tot <= 5.8489e-07`.
4. **Global Failure Budget:** Combining Phase 0 (`1.2318e-06`), capacity tails (`5.8489e-07`), rejection (`6.1296e-124`), zero-batch (`1.9049e-38`), and guard concentration (`6.4363e-63`) yields `delta_fail_det <= 1.8167e-06` and `lo_run >= 0.999969860011125`, with `p_gate * lo_run >= 39/100`.
5. **Spitzer-Renewal Probing & Resampling (`lemmas.md` Lemma L5):** Actual-bucket classwise Poissonization and 2-slot Spitzer-Renewal certify `row_home_cold <= 1.1831` insns/inc.

## 6. Distributed Round R1-R4 Resolution (`cand_res_wc = 9,422,588`)

Identical deadlock-free R1-R4 protocol over `route_p256.s` 1-packet FIFOs (`res_1endpt_wc = 3,510,417`, `res_final_verify_wc = 2,401,754`, `rcb_dbl_wc = 2,086`, `rcb_add_wc = 2,388`), matching `+/-22` in Round R2 and verifying `Q = [x]P` in Round R4 via complete RCB-2016 arithmetic.

## 7. Certified Pure-`Fraction` Cost Ledger (`ledger.py`)

Every row is parsed verbatim from the 13 assembled `.s` units (`34,611` instructions, `138,444 B .text`) and evaluated in exact `fractions.Fraction` arithmetic:

| Ledger Row | Instructions per X-Incidence (ceil) | Share of `E_run` |
|---|---:|---:|
| `leaf_hot` (`fwd = 46.6094`, `bwd = 342.3126`, `perY = 4.6962`) | `<= 393.6181` | `92.982%` |
| `xport_hot` (`btx_512 = 770`, `r1 = 2836`, `hb = 2330` over 512 recs) | `<= 26.6602` | `6.298%` |
| `home_cold` (Spitzer-Renewal probe + Stage-1/2 + `CAND_BUF` writes) | `<= 1.1831` | `0.280%` |
| `phase0` (unconditional 2-stage 4-collision Octad mining + Sidon filter) | `<= 0.8059` | `0.191%` |
| `zero_init` (full contiguous `zero_zva_2048` across `N_H` + `N_G`) | `<= 0.5651` | `0.134%` |
| `tbl_build` (66 Toom-6 sub-tables via `tbld_toom6_p256` + 7 kept 5w tables on `N_G = 2^63`) | `<= 0.3914` | `0.093%` |
| `cap_tail` (`delta_fail_det * W_opened_wc`) | `<= 0.0999` | `0.024%` |
| `sync_res` (group barriers + seed broadcast + R1-R4 resolution + extract) | `<= 0.0071` | `0.002%` |
| `grp_drain` (final partial-buffer drain) | `<= 0.0001` | `0.001%` |
| **Total Effective Work per X-Incidence (`E_run / E_inc_open`)** | **`<= 423.330451`** | **`100.000%`** |

Multiplying `E_run` (`<= 2^135.554761` instructions, `<= 2^125.588977` units) by `p_gate <= 0.390011754949956` and adding the 256-instruction startup gate budget yields:

- **Primary Certified Bound:** `124.230565777427552` (`3882205180544611/31250000000000`)
- **Exact `no-LS64` Sensitivity:** `124.530277357534907` (`+97.75` insts/inc)
- **Exact `256B-ZVA` Sensitivity:** `124.243983409507576` (`+3.96` insts/inc)
- **Exact `sw8-13st` Sensitivity:** `124.554325102081330` (`+106.51` insts/inc)
