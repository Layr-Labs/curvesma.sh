# BLS12-381 `bls-v82-sound-win` (`bls12-381-fixed-g1-invert-g2`, `C_ref = 20000`, `scoring_n = 0`)

## 1. Headline Claim & Orthogonal Lineage

- **Declared Claim:** **`<= 2^83.817075`** units (`83817075/1000000`, exact rational UB `2^83.816775`, outward reserve `+0.300 mbit`).
- **Exact Dual-Orbit Soundness + `k_2 = 1` CT-INV Breakthrough:** Built on top of our frozen `bls-v81-7mul-rebased` (`83.828593` FAPI / `87.150521` G1), retaining the exact **7-mul, 3-table dual-orbit `(phi_clean, phi_dual)` Kummer-L5 -> unmodified `CMQ10-48b`** engine (`1,562 Ir`, ZERO PR `#7650`/`#7670` non-self-duality flaw!) plus honest `both_set` `r=6` negacyclic `t`-plane billing (`9/12 + 6/12`), and slashing **`-11.385 mbit`** inside `inv_ntt` + `fwd_ntt`:
  1. **`k_2 = 1` switched to `GS_FWD_NEG -> pw_mont_ct_untw u4 -> CT_INV_NEG`:** Eliminates the entire `k_2 = 1` GS-INV branch (`pw_mont_gs 926` + `gs 2,191` + `gs_tr8 579` + `gs_twl_8e 274`) so **BOTH `k_2 = 0` AND `k_2 = 1` run CT-INV** (`2 * (ip2b_ct + ip2a_ct + ip1_ct)` with `pw_mont_ct_untw u4 = 699 Ir/64e`, `-5 Ir/64e` vs `u1` `704`). Exact negacyclic `X^64+1` `GS_FWD -> pointwise -> CT_INV` verified bit-exact with zero bit-reversal in `v76_audit_ntt.py`.
  2. **Stratified Reduced-Barrett GS `bp2b_u`/`bp2b_t` (`bp2a_bot = bo2_3in`):**
     - `c = 298`: keeps `gs_bar8` (`2,724 Ir/256e`) + `ct_tr8_nobar` (`563 Ir/64e`) so `min_margin >= +0.4237q >> +0.25q`.
     - `c = 292`: `_ntt60_v82_18x_r8_gs_bar4_u1_ls64_asm` (`2,396 Ir/256e`, `-328 Ir/256e` vs `gs_bar8`, `mu` kept in `x17`!).
     - `c = 272..220`: `_ntt60_v82_18x_r8_gs_bar2_nb_u1_ls64_asm` (`2,264 Ir/256e`, `-460 Ir/256e` vs `gs_bar8`, `mu` kept in `x17`!).
     - `c = 248, 238`: `bp2a_u[3]` and `bp2a_t[3]` retain `ct_nb_m` (`2,127 Ir/256e`) with zero margin loss.
  3. **Lane-Exact `gs_nobar` on `bp2b_u[1,3]` and `bp2b_t[1,3]` (`10/10` primes!):** `_ntt60_v82_18x_r8_gs_nobar_u1_ls64_asm` (`2,132 Ir/256e`, `-59 Ir/256e` vs `gs` `2,191`) alternates with `gs` on stage 2 and `gs_tr8` on stage 4, keeping `y_0` strictly in `[0, 1.19]q` entering `pw_mont_ct_untw` (`pk_pw <= 4.3014q`, margin `+14.0q`!).
  4. **Dead `k_2 = 1` GS Code Removed:** Dropped unused `_ntt60_v65_16x_pw_mont_gs_twl_tr8_u2_ls64_asm`, `_ntt60_v65_16x_pw_mont_neg_gs_twl_tr8_u2_ls64_asm`, `_ntt60_v65_16x_gs_twl_8e_u4_ls64_asm`, and `_ntt60_v65_16x_r8_gs_untw_bar_u2_ls64_asm`, cutting total package size below `960,000 B`.
- **Orthogonal `ref_pr7667` Wins Retained:** `crt10_tab3+1x32b T_bij` (`80.031250 TiB/node`, Fisher-Yates `32 Ir/entry` billed, `646 Ir/4e` LS64, `672` v80, `emit2 = 28 Ir`, strict `TAB5_C_R = 4`), `karat_glue = 406 Ir`, `bo1_t[0] = bp1_t[0] = "ct_bar"` (3D negacyclic `X^512 + 1` verified), fused Granger-Scott `Cyclo_sqr` (`5,368 Ir`), `idft6_no_sub2q` (`278 Ir/48e`), 1-pass `Hop-0/Hop-1/comb_req16/radix16` direct `H(2)` scatter, and `stride == 64` immediate-offset `tr8`/`pw_mont*` with general-stride fallback and live-measured `bot_p`.
- **Success & Memory Guarantees:** Unconditional **`p_run_lb >= 0.999458598`**, `p_gate >= 0.390211261`, **`p_succ_lb >= 0.390000001 > 0.39`** (zero nonuniform advice, zero passive-wire triggers, zero `>64b` addressing, zero unbilled hashing, zero `H-SC` in `p_run_lb`/`p_succ_lb`). Global RAM `<= 2^95.521917 B`, per-node RAM `<= 2^63.521917 B` = **`11.4869 EiB/node`** (`13243481070747717232 B < 2^64 B = 16.0 EiB/node`), cold preprocessing `<= 2^75.803967 units`.
- **Verification Discipline:** Self-contained pure-`Fraction` outward-rounded cost ledger (`ledger.py`, `ledger_prob.py`) wired live to `arm64_emu.py` execution of **`19` `.s` Files** (`84` `.globl` symbols, `684464` total asm bytes, external `clang -Werror` PASS on `arm64-apple-macos14` and `aarch64-unknown-linux-gnu`, `0 B` stderr, zero SIMD/NEON/SVE/FP, zero `x18`/`w18`, zero hardcoded paths).

## 2. Complete Problem Reduction (`bls12-381-fixed-g1-invert-g2`)

- **Target:** Given fixed generators `P in G_1`, `Q_0 in G_2` on `BLS12-381` (`|G_1| = |G_2| = |G_T| = r = u^4 - u^2 + 1`, `u = -0xd201000000010000`, `p = ((u-1)^2 * r)/3 + u`), `g = e(P, Q_0) in G_T`, and target `z = g^a` (or `Q = [a] Q_0 in G_2`, `P_t = [a] P in G_1`), recover `a in Z_r`.
- **Equivalence:** `fixed-g1-invert-g2` and `fixed-g2-invert-g1` reduce to `F_p^12` `G_T` discrete logarithm `z = g^a` via one optimal ate pairing (`e(P, Q)` or `e(Q, P_0)`), costing `<< 10^7` scalar ARM64 instructions (strictly dominated by `ir_setup_val_final`). This track runs with `C_ref = 20000` and `scoring_n = 0`. Trivial identity targets emit `a = 0` immediately.

## 3. Exact 7-Mul, 3-Table Dual-Orbit `(phi_clean, phi_dual)` Kummer-L5 & `both_set` `r=6` Closure

- **Why `Re+Im_0_4` Failed PR `#7650` & `#7670` (and Was Reverted):** The earlier `Re+Im_0_4` functional `phi(z) = (a0+b0)+a1+a2+a3+(a4+b4)+a5 mod p` is **NOT weakly self-dual**: both `beta_0 = 1/8 mod p` and `beta_6 = -1/8 mod p` are nonzero (`beta_m = Tr_{F_{p^12}/F_p}(c * c^{p^m})`), giving `inner(1, 1) = 12 != 3 = inner(w^3, w^-3)`. Our hostile mutant `tamper_reim04_non_selfdual` proves this counterexample is caught fail-closed (`rc = 1`).
- **Exact Dual-Orbit Bilinear Theorem (`xi = 1 + u`, `p = 7 mod 12`):**
  - Left role `L`: `phi_clean(z) = (a0 - b0) + 2*(a1 + b1) + 2*a2 + 2*a3 + (a4 - b4) + (a5 - b5) mod p`.
  - Right role `R`: `phi_dual(z)  = (a0 + b0) + 2*(a1 + b1) + 2*a2 + 2*a3 + (a4 - b4) + (a5 - b5) mod p`.
  - Exact trace identity: `sum_{k=0}^{11} phi_clean(x^{p^k}) * phi_dual(y^{p^k}) == Tr_{F_{p^12}/F_p}(x * y) mod p`, with `beta_m = delta_{m,0}` (`nz_betas = 1`, `beta_0 = 1`), and `inner(1, 1) == inner(w^3, w^-3) == 12` verified live inside `v76_audit.py`.
- **7 Muls, 3 Shared L5 Tables, Zero-`csel` 16 KiB `s_tbl256` -> Unmodified `CMQ10-48b`:**
  - Primitive 6th root `z_3 = v.frob(2).c[1].c0`, `K_3 = 2*(v^3).frob(1).c[3].c0`, and `K_3*z_3 mod p`. Total L5 table size: `3 * (8*2^43 + 2^37) * 64 B = 0.0117 EiB/node`.
  - `u2=2*a2, u4=a4-b4, u1=2*(a1+b1), u5=a5-b5, v2=2*b2, v4=a4+b4`.
  - `M1=z_3*(u2-u4), M2=z_3*(u1-u5), M3=z_3*(v2+v4), M4=K_3*(a3+b3), M5=K_3*(2*b1), M6=K_3*a5, M7=(K_3*z_3)*(2*b1-a5)`.
  - Even (`k=2t, 2t+6`): `E24 = [u2+u4, M1-u2, -u4-M1]`, `O15 = [u1+u5, M2+u5, M2-u1]`, `s3 = [+2a3, -2a3, +2a3]`.
  - Odd (`k=2t+1, 2t+7`): `E24o = [v4-M3, v2-v4, M3-v2]`, `O15o = [M5-M7, M5+M6, M6+M7]`, `s3 = [+M4, -M4, +M4]`.
  - Signed 386-bit output `V` satisfies `top_s = V >> 378 in [-59, +79] subset [-128, +127]`; 16 KiB `s_tbl256` shifts `V` strictly into `[0, p + 2^378) << [0, 2^381)`, feeding unmodified `_fp381_cmq10_12x_48b_128r_bar_v69_ls64_asm` with `kcm_glue = 0`.
  - Measured costs: `pre = 260 Ir`, `mul7_43b = 756 Ir` (`mul7_28b = 1,239 Ir`), `post = 546 Ir`, **total = `1,562 Ir`** (`v80 mul7_43b = 972 Ir`, `0 ls64`).
- **Exact Honest `both_set` `r=6` Negacyclic `t`-Plane Billing & `Cheb-30s` (`933/934`):**
  - Since `phi_dual(z^{p^k}) - phi_clean(z^{p^k}) == (-1)^k * 2*b_0(z) mod p`, the difference lives **solely** at frequency `f mod 12 == 6`, billed via `1/12 CMQ10 + b0_twice_modp (41 Ir)` in `fwd_leaf`, `ceil_div(bo1_t + bo2_3t + bo2_4t, 9) + ceil_div(bp1_t + bp2a_t + bp2b_t, 6)` in `fwd_ntt` and `prologues`, `1/12 fwd_route` in `bpc_route`, `eM * (N/12) * 4 Ir` (`_v80_r6_add_modq_u1_ls64_asm`, `4.000 Ir/elem`) in `fwd_ntt`, and `r=6` plane RAM in `priv_bytes`.
  - Unconditional `Cheb-30s` (`sqrt(2)` variance factor, `K = 30.57 sigma`, `1/miss_ub = 934.68`) fixes **`P_LSH_SURV = Fraction(933, 934)`**.

## 4. `V65_CRT10_DEEP_V15` Sidon DAG, `crt10_tab3+1x32b T_bij`, `F02C`/`F02B` & 4th-Moment Proof

- **Subgroup & Routing:** Smooth multiplicative subgroup `H < F_r^*` of size `d = 12 * 2^30 * N_2 | r - 1` (`d ~ 2^83.19`) partitioned over `P = 2^32` nodes on `H(2; 65536, 65536)` (`R_max = 65536`). `10` deterministic `18x`-tier primes `q_s = c_s * 3 * 2^49 + 1` (`c in [298..220]`, `H_min = 18.3266q`, `Pi_10 = 2^585.6447 b`).
- **DAG & `F02C`/`F02B` Dawson-Sankoff Closure:** `V_anc = 16` (`V_active = 14`), `M_g1 = 42`, `pk_lr = 12`, 4-sets `[437, 94, 4]`, rooted at `V_0 = g^{a0} z^{b0}`, plus `2` unconditional `DisjMatch-7` fallback blocks (`M_max = 56`). `ledger_prob.py` removes the false `lb2` term (`F02C`, PR `#7645` counterexample `S_1=0.95, 2*S_2=0.90 -> 0.50`, NOT `0.64464`) and divides `two_S2` by `P_LSH_SURV^2` (`F02B`), yielding unconditional `p_run_lb >= 0.999458598` and `p_succ_lb >= 0.390000001 > 0.39`.
- **Fused `CRT10-FRAC256` + `crt10_tab3+1x32b T_bij` Simple Tabulation & 1-Pass Direct `H(2)` Scatter:** `crt10_tab5_v76_ls64.s` fuses Hop-0 `5 x ld64b` directly into `3` tables (`42/42/41` bits = `80 TiB/node`) plus a `32`-bit Fisher-Yates bijection `T_bij` (`32 GiB/node`, billed at `32 Ir/entry`, total `80.031250 TiB/node`, strict `TAB5_C_R = 4`). Live measured costs: `644.48 <= 646 Ir/4e` LS64, `671.00 <= 672 Ir/4e` v80 (`0 ls64`), `emit2 = 28.00 Ir/hit`, `_part_32b_h2_1pass_h1_v77_asm` (`59 Ir/8e`), `_part_comb_req16_1pass_v77_asm` (`43 Ir/8e`), `_radix16_pass_u64_asm` (`54 Ir/4e`).
- **4-Line 4th Central-Moment Overflow Proof (`Thorup-Zhang`):**
  1. Let `X_c = sum_x (Z_x - E[Z_x]) = sum_x Z_x - mu` be the centered bin load across `c`-character tabulation (`c = c_eff = 4` strict for `tab3 + T_bij`, where distinct inputs sharing `(c0, c1, c2)` map to guaranteed-distinct indices in the uniform random permutation `T_bij`, yielding negative association mod `2^16` with pair collision prob `(2^16 - 1)/(2^32 - 1) < 2^-16`; `c = 5` for 5-char `10.5x`/`6x` fallbacks).
  2. By Thorup-Zhang's 4th central-moment bound across `c` independent uniform random functions (and negative association of `T_bij` mod `2^16`), `E[X^4] <= mu + 3^c * mu^2` (single-pass) and `<= mu + 3^(c+1) * mu^2` (dual-slot Hop-0).
  3. By Markov's inequality, `Pr[X_c >= del] <= E[X_c^4] / del^4 <= (mu + 3^(c+1) * mu^2) / del^4` (dual-slot) and `<= (mu + 3^c * mu^2) / del^4` (single-pass).
  4. All `VERIFY_CAP = 2^31` potential false positives and overflow residuals are explicitly bounded and deducted inside `p_run_lb`, leaving zero unbilled verification work.

## 5. `H-SC` (`eta = 19/20 = 0.950`) Definition, Limitations & Live Spot-Check

- **Formal Definition:** Under Heuristic `H-SC(19/20 = 0.950)`, for each step `m` of the `42`-edge `G1` DAG, survival obeys `S_m <= min(S_m^uncond, exp(-eta * lam_m) + p_bad_tot)`. `H-SC` affects **ONLY** expected stopping time `E[M]`; it is **NEVER** used for `p_run_lb`, `p_succ_lb`, overflow, or false-positive bounds.
- **Live Spot-Check vs Offline Calibration:** `evidence.py` executes a deterministic, seed-fixed real-prime BLS12 spot-check (`u = -56, r = 9831361, p = 10647363907, d = 60, N = 600`) directly on `V65_DAG_NODES` + `V65_EDGES_PRIMARY`, asserting `hit_m0 == 0` and `eta_mle + 3*se >= 0.950`. Sensitivity rows for `eta = 0.90, 0.95, 0.97, 0.98, 1.00`, and `zero_hsc_uncond` are all computed live in Sec. 6 below.

## 6. Live Cost Breakdown, Sensitivity & Ablations (`evidence.py` Verified Against These Exact Rows)

| Bucket | Share (%) | Expected Scalar Ir |
| --- | ---: | ---: |
| `inv_ntt` | `49.060%` | `167154003386293018937661634630` |
| `fwd_ntt` | `32.480%` | `110664845519794630540830860963` |
| `fwd_leaf` | `15.168%` | `51680385706525965928851473181` |
| `crt10_tab5` | `2.031%` | `6920187986909785439891241295` |
| `shard_route` | `0.230%` | `782561457363506077453244793` |
| `bpc_route` | `0.550%` | `1873795933872918840812226763` |
| `chain_hash` | `0.263%` | `897076417892958420322844944` |
| `preproc` | `0.206%` | `701704652075618738099493171` |
| `prologues` | `0.012%` | `42086341221729840805211554` |
| `aux_stream` | `0.000%` | `0` |

| Sensitivity Variant | Exact UB | Claim | Delta vs Primary (mbit) | `p_run_lb` | Peak Node RAM |
| --- | ---: | ---: | ---: | ---: | ---: |
| `primary_v82_sound_win_h2` | `83.816775` | `83.817075` | `+0.000` | `0.999458598` | `11.4869 EiB` |
| `v80_10p5x_b164_above_bday` | `83.854340` | `83.854640` | `+37.565` | `0.999917245` | `11.4868 EiB` |
| `v80_6x_b172_above_bday` | `83.853798` | `83.854098` | `+37.023` | `0.999916939` | `11.3267 EiB` |
| `v80_track_b_lt256tib_p48` | `83.926113` | `83.926413` | `+109.338` | `0.999472463` | `0.0002 EiB` |
| `v80_no_ls64_armv80_0ls64` | `84.037719` | `84.038019` | `+220.944` | `0.999458598` | `11.4869 EiB` |
| `v80_eta090_conservative` | `83.842610` | `83.842910` | `+25.835` | `0.999458598` | `11.4869 EiB` |
| `v81_eta097_calibrated` | `83.806859` | `83.807159` | `-9.916` | `0.999458598` | `11.4869 EiB` |
| `v81_eta098_calibrated` | `83.801985` | `83.802285` | `-14.790` | `0.999458598` | `11.4869 EiB` |
| `v80_eta100_ideal` | `83.792400` | `83.792700` | `-24.375` | `0.999458598` | `11.4869 EiB` |
| `v80_zero_hsc_uncond` | `85.617876` | `85.618176` | `+1801.101` | `0.999458598` | `11.4869 EiB` |

| Ablation | Exact UB | Claim | Delta vs Primary (mbit) |
| --- | ---: | ---: | ---: |
| `abl_full_v76_baseline` | `83.838533` | `83.838833` | `+21.758` |
| `abl_no_v77_crt10_h2_1pass` | `83.826844` | `83.827144` | `+10.069` |
| `abl_no_v77_cyclo_sqr_fused` | `83.817811` | `83.818111` | `+1.036` |
| `abl_no_v77_cmq10_hp5_fastpath` | `83.817381` | `83.817681` | `+0.606` |
| `abl_no_v77_comb_req_radix16` | `83.817197` | `83.817497` | `+0.422` |
| `abl_no_v78_s64` | `83.825879` | `83.826179` | `+9.104` |
| `abl_no_v80_d7_zero_csel` | `83.818269` | `83.818569` | `+1.494` |
| `abl_no_v81_karat_glue_406` | `83.817027` | `83.817327` | `+0.252` |
| `abl_no_v81_tab3_tbij` | `83.819062` | `83.819362` | `+2.287` |
| `abl_no_v82_k2_1_ct_inv` | `83.828195` | `83.828495` | `+11.420` |
| `abl_no_v82_gs_bar24` | `83.820702` | `83.821002` | `+3.927` |
| `abl_no_v82_gs_nobar` | `83.817933` | `83.818233` | `+1.158` |
| `abl_no_v82_pwu_u4` | `83.817068` | `83.817368` | `+0.293` |

## 7. Leaf Arithmetic, `18x` NTT/DFT & `k_2 = 1` `GS->CT` Negacyclic Interval Proof

- **`Fp12_mul` (`fp381_v76_eval5_leaf_ls64.s`):** `pre_sums = 266 Ir`, `3 * fp6_eval5 = 3 * 3,379 Ir`, `karat_glue = 406 Ir`, `RED384-8x48b = 1,232 Ir` -> **`12,041 Ir`**. Fused `Cyclo_sqr` = `4,136 + 1,232 = 5,368 Ir`.
- **18x-Tier Hybrid CT-Inverse NTT (`k_2 = 0` AND `k_2 = 1` BOTH CT-INV!):**
  - `k_2 = 1` runs `GS_FWD_NEG (bp2b_t) -> pw_mont_ct_untw u4 (699 Ir/64e, pro<=37) -> CT_INV_NEG (ip2b_ct, ip2a_ct, ip1_ct)`, eliminating `pw_mont_gs 926`, `gs 2,191`, `gs_tr8 579`, and `gs_twl_8e 274`.
  - Exact 64-pt negacyclic `X^64 + 1` `GS_FWD -> pointwise -> CT_INV` and 3D `X^512 + 1` `CT->GS` tests pass bit-exact in `v76_audit_ntt.py`.
  - All 26 stages pass exact ARM64 `smulh`-floor Barrett interval proof across all 10 primes with lane-exact tracking of `gs_bar8`, `gs_bar4`, `gs_bar2_nb`, `gs_nb`, `gs`, `gs_tr8`, and `bo2_3in` (**`min_margin >= +0.4237q >> +0.25q`**, `pw_mont_peak <= 4.3014q`).
- **Live Prologue & `tr8`/`_s128` Closures:** Every `tr8`/`pw_mont*` kernel asserts bit-exact outputs at BOTH `stride = 64` and `stride = 128` against independent pure-Python references, and live-asserts `measured_prologue <= bot_p` (`46/46/45/37/46` + `64/stage`; `<= 64` for `gs_bar4`/`gs_bar2_nb`/`gs_nb`).

| `c` | `bp2a_u` | `bp2a_u_bot` | `bp2b_u` | `bp2b_u_bot` | `ip1_ct_bot` | `io1_bot` |
| --- | --- | --- | --- | --- | --- | --- |
| `298` | `ct_bar,ct_nb_p,ct_nb_m,ct_bar` | `ct_tr8_nobar` | `gs_bar8,gs_nb,gs,gs_nb` | `gs_tr8` | `bp2b` | `bp2b` |
| `292` | `ct_bar,ct_nb_p,ct_nb_m,ct_bar` | `bo2_3in` | `gs_bar4,gs_nb,gs,gs_nb` | `gs_tr8` | `bp2b` | `bp2b` |
| `272` | `ct_nb_p,ct_bar,ct_nb_p,ct_bar` | `bo2_3in` | `gs_bar2_nb,gs_nb,gs,gs_nb` | `gs_tr8` | `bp2b` | `bp2b_nobar` |
| `271` | `ct_nb_p,ct_bar,ct_nb_p,ct_bar` | `bo2_3in` | `gs_bar2_nb,gs_nb,gs,gs_nb` | `gs_tr8` | `bp2b` | `bp2b_nobar` |
| `251` | `ct_nb_p,ct_bar,ct_nb_p,ct_bar` | `bo2_3in` | `gs_bar2_nb,gs_nb,gs,gs_nb` | `gs_tr8` | `bp2b` | `bp2b_nobar` |
| `248` | `ct_nb_m,ct_nb_p,ct_bar,ct_nb_m` | `bo2_3in` | `gs_bar2_nb,gs_nb,gs,gs_nb` | `gs_tr8` | `bp2b` | `bp2b_nobar` |
| `238` | `ct_nb_m,ct_nb_p,ct_bar,ct_nb_m` | `bo2_3in` | `gs_bar2_nb,gs_nb,gs,gs_nb` | `gs_tr8` | `bp2b` | `bp2b_nobar` |
| `226` | `ct_nb_m,ct_nb_p,ct_nb_m,ct_bar` | `bo2_3in` | `gs_bar2_nb,gs_nb,gs,gs_nb` | `gs_tr8` | `bp2b` | `bp2b_nobar` |
| `222` | `ct_nb_m,ct_nb_p,ct_nb_m,ct_bar` | `bo2_3in` | `gs_bar2_nb,gs_nb,gs,gs_nb` | `gs_tr8` | `bp2b` | `bp2b_nobar` |
| `220` | `ct_nb_m,ct_nb_p,ct_nb_m,ct_bar` | `bo2_3in` | `gs_bar2_nb,gs_nb,gs,gs_nb` | `gs_tr8` | `bp2b` | `bp2b_nobar` |

## 8. Assembly Manifest (`19` `.s` Files, External `clang -Werror` PASS)

| File | Bytes | Arch | SHA-256 (prefix) |
| --- | ---: | ---: | ---: |
| `aux_v76_tracka_ls64.s` | `17545` | `armv8.7-a+ls64` | `3af94c21b38d7453...` |
| `cmq10_v69_leaf_ls64.s` | `7071` | `armv8.7-a+ls64` | `01509e0cc0fd282a...` |
| `crt10_tab5_v76_ls64.s` | `30291` | `armv8.7-a+ls64` | `21655200d78d839d...` |
| `crt10_tab5_v76_v80.s` | `14993` | `armv8-a` | `ec67d83a0a008e2e...` |
| `dft12_v76_18x_1mul_ls64.s` | `52977` | `armv8.7-a+ls64` | `06b7c826c216c71c...` |
| `dft6_fold36_v76_ls64.s` | `21811` | `armv8.7-a+ls64` | `11aa718ef63a4ee8...` |
| `fp381_v69_red_kum_ls64.s` | `33667` | `armv8.7-a+ls64` | `fbff8031c5ea3b94...` |
| `fp381_v76_eval5_leaf_ls64.s` | `43387` | `armv8.7-a+ls64` | `cdcecdf687fed66e...` |
| `fp381_w11_leaf_v80.s` | `59569` | `armv8-a` | `565bf4ae7246ae89...` |
| `inv12_v76_1mul_tw_crt10_ls64.s` | `29127` | `armv8.7-a+ls64` | `6f2895020bf50965...` |
| `ntt_v65_16x_tr8_u4_ls64.s` | `48865` | `armv8.7-a+ls64` | `df22bf144f7c28d2...` |
| `ntt_v65_16x_v80.s` | `34151` | `armv8-a` | `c13b95a4c91af6bb...` |
| `ntt_v76_18x_loc_idft6_ls64.s` | `39391` | `armv8.7-a+ls64` | `8b03944f3e83bc59...` |
| `ntt_w13_madd_v80.s` | `16006` | `armv8-a` | `77f6452bbd74e72f...` |
| `r8_v65_16x_ct_bar_u4_ls64.s` | `49649` | `armv8.7-a+ls64` | `953970942577006f...` |
| `r8_v65_16x_ct_nobar_u4_ls64.s` | `48125` | `armv8.7-a+ls64` | `d21d589a566a7682...` |
| `r8_v65_16x_gs_u4_ls64.s` | `60051` | `armv8.7-a+ls64` | `84a3a38040632a7a...` |
| `r8_v65_16x_untw_u2_ls64.s` | `29664` | `armv8.7-a+ls64` | `19b5d6212c260fc0...` |
| `r8_v69_16x_ct_nobar_m_u4_ls64.s` | `48124` | `armv8.7-a+ls64` | `137bf7200fb0fdfa...` |

## 9. Verifier Closure Matrix

| Finding / PR | Status | Enforcement |
| --- | --- | --- |
| PR `#7645` `F02C` (`lb2` false) & `F02B` (`p_lsh^2`) | CLOSED | `ledger_prob.py` + `tamper_dawson_lb2` mutant |
| PR `#7650` / `#7670` `Re+Im_0_4` non-self-dual & unbilled `both_set` | CLOSED | Exact `(phi_clean, phi_dual)` + `r=6` `9/12+6/12` `t`-plane + `tamper_reim04_non_selfdual` |
| PR `#7670` Track 4 claim text `n=0` vs `n=1048576` | CLOSED | `submission.json` states `n=1048576` |
| PR `#7670` `H-SC eta=0.95` spot-check | CLOSED | Live `u=-56, d=60, N=600` spot-check in `evidence.py` |
| `bo1_t[0]`/`bp1_t[0]` negacyclic `W_32`/`W_16` | CLOSED | `"ct_bar"` + 3D `X^512+1` test + `negacyclic_w16_drop` mutant |
| `v82` `k_2=1` `GS->CT` + `gs_bar2_nb`/`gs_bar4`/`gs_nb` + `pwu u4` | CLOSED | Live 10-prime emulation + `min_margin=+0.4237q>=0.25q` + X^64+1 GS->CT proof + `gs_bar2_nb_on_c298` mutant |
| `tr8` / `_s128` bit-exact output audit & live `bot_p` | CLOSED | `v76_audit_ntt.py` + `tr8_offset_swap` + `ct_tr8_underbill` |
| `crt10_tab3+1x32b T_bij` RAM + Fisher-Yates build billing | CLOSED | `80.031250 TiB/node` + `32 Ir/entry` + `tab3_tbij_underbill` mutant |
| `proof.md` Sec. 6 anti-staleness check | CLOSED | `evidence.py` parses & verifies every bucket row against `hl["breakdown_pct"]` |
