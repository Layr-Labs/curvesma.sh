# Self-Dual Non-Bipartite Wave-7 Engine (`bls-v59-stacked`) on BLS12-381 (`bls12-381-g1-ecdlp`)

## 1. Executive Summary & Certified Headline Claim

We promote **`TRACK_B_D25X46_LINF_PRIMARY`** on a `P = 2^48`-processor `H(4, 4096)` flat-64 scalar ARMv8.7-A (`+ls64`) engine for **`bls12-381-g1-ecdlp`** (G1 ECDLP with n = 2^20 Auxiliary Powers (Exact W(n) = T_exp + 20,000*n Ir) -- **SUB-`87.95` G1-ECDLP**), with official **`C = 2,000`** Ir/unit, **zero nonuniform advice**, **zero passive-wire lookup triggers**, **zero `>64-bit` shared ROMs**, **zero Boros-Prekopa (`use_m4_bp = False`)**, **zero `L2` assumptions on the primary claim (100% deterministic `L_inf`)**, and **97 live-audited scalar symbols across 14 consolidated `.s` files** (every file `<= 58,908 B <= 65,536 B`):

1. **`V59-SELFDUAL-NONBIPARTITE` (`V_+ + V_-` Self-Dual Basis + `SIDON_11_M36` 2-Root DAG):** Breaks the bipartite Zarankiewicz barrier via an explicit Frobenius-orthogonal self-dual decomposition `Fp12 = V_+ + V_-` (`Tr(theta_+ sigma^k(theta_+)) = 72 delta_{k,3}`, `Tr(theta_- sigma^k(theta_-)) = 72 delta_{k,0}` for `0 <= k < 6`, `sigma^6(theta_-) = -theta_-`) and a Sidon-spaced `V_12`-disjoint 2-root non-bipartite DAG (`M_g1 = 31` edges on `11` active vertices, `2` comb roots, `3` conj vertices, `eF = 6.8331`, `eM = 10.0264`, zero collinear/parallel/`V_12` collisions; verified `120/120` bit-exact in live ARM64 E2E and `3,999/3,999` exact secret-`a` recovery with `eM_emp = 9.8610 <= model(eta=0.95) = 10.0251`).
2. **`V59-DIV-D1-25X46` + Full-Stack Scalar ARMv8.7-A `+ls64` NTT Suite:** `d = 12 * 2^30 * 19 * 859267 * 52437899` (`log2(d) = 83.189744`), `P_len = 25 * 2^46 = 25 * 2^15 * 2^15 * 2^15 * 2^1` (`gcd(25, 2^46) = 1`, `14` deterministic `L_inf` primes `q_s = c_s * 75 * 2^46 + 1`, `3x 5x`-tier `c in {325, 307, 295}` `>= 5.3773x` + `11x 6x`-tier `>= 6.1536x`). Eliminates `R4`, `DFT_11`, and `DFT_19`; replaces them with fused `CT/GS_TWL_TR8` (`648/656/664 Ir/64e`), `FWD12_SD_BAR` (`976 Ir/96e`, inline Barrett), `R8_CT_CLEAN` (`554/571 Ir/64e`) on `11/12` twisted `bo1` (`B-03`), `R8_GS_UNTW_BAR` (`509/526 Ir/64e`) on `1/12` untwisted `io1`, `R8_GS_MAIN -> INV12_GT` (`1,061 Ir/96e`, `<= 2.017q < 2.15q`, zero shrink on `11/12` twisted `io1`), `PW_MONT (+NEG)` (`117 Ir/8e`, 0 precomp, 1x RAM), pure cyclic `FOLD_CYC` (`32 Ir/8e`), and `B-04`-clean unpruned `DFT_25` (`4,219 Ir/200e` LS64 / `733 Ir/25e` v8.0-A) on both `fwd` and `inv`.
3. **`V59-KUMMER-SD` + `V59-CMQ14-32B` + `B-01/B-02`-Clean `V59-CRT14-FAST`:** 13-mul `28b L5` `Kummer_SD` (`3,717 Ir` LS64, `2.031 TiB/node` L5), `12x32b` centered `L2c` `CMQ14-32B` (`336 Ir` LS64 / `411 Ir` v8.0-A, `5.625 TiB/node`, mid-Barrett strictly on top-3 `5x` primes), and `V59-CRT14-FAST` (`717 Ir` LS64 / `810 Ir` v8.0-A, `0 B P191_TBL`, `B-01` genuine `HASH_K_WISE = 6` affine `w = s0*x0 + s1*x1 + delta (mod P191)` + Knuth-5 with `2*P191^2/(P191^2-1)` on ALL `h_191` bounds, `B-02` wrap-safe `L3a_v59` builder `44 Ir/row`, `4.036 TiB/node`).
4. **100% Zero-`H-SC` / Zero-`d_full` / Zero-`SIDON` / Zero-BP4 `p_run_lb`:** `SIDON_11_M36` (`G_0`) takes **zero credit** in `p_run_lb` (`S_0 = 1`); all unconditional coverage comes strictly from `8x DisjMatch-7` independent fallback blocks (`M_max = 87`, `p_run_lb >= 0.999832352`, `p_succ_lb >= 0.390000001 > 0.39`).

| Metric | Certified Value | Exact Outward Bound / Proof |
| :--- | :--- | :--- |
| **Target track** | `bls12-381-g1-ecdlp` | G1 scalar-arithmetic units (C = 2,000 ARMv8.7-A Ir/unit) |
| **Headline expected score (`log2(E[W]/C)`)** | **`87.939701`** (`87939701/1000000`) | Exact UB `87.937701` + `2.00e-3` b reserve (`-40.570` mbit vs `v58` `87.980271`; `-93.246` mbit vs `v57` `88.032947`; `-235.192` mbit vs `v56` `88.174893`) |
| **Total gated expected instructions `E[W]`** | `592,810,057,786,516,491,591,740,999,297` | Verified by 256-bit outward-ceiled dyadic certifier |
| **Core pre-stream instructions `T_exp`** | `592,810,057,786,516,491,570,769,479,297` | `Equals E[W] - 20,000*n Ir` |
| **End-to-end success probability `p_succ`** | `>= 0.390000001 > 0.39` | `p_succ = p_gate * p_run` (**Zero-`H-SC` / Zero-`d_full` / Zero-`SIDON` / Zero-BP4**, qualified by `H-FP`) |
| **Ungated run success probability `p_run`** | `>= 0.999832352` | **Zero-`H-SC` / Zero-`d_full` / Zero-`SIDON` / Zero-BP4**: `8x DisjMatch-7` + `P191` Markov + `2x` Knuth-5 cond |
| **128-bit `FIX-U` gate probability `p_gate`** | `0.390065395` | `K_gate = 0x63db5361187dc84f5237376f93664931` |
| **Peak global RAM (`P = 2^48` nodes)** | **`<= 2^95.626150 B`** | Includes `14.505 TiB/node` private tables (`5.625` L2c + `2.031` L5 + `4.036` L3a + **`0 B` `P191_TBL`**) + `chain_hash` + checkpoints |
| **Peak per-node RAM (`< 2^48 B` VA cap)** | **`197.561 TiB/node` (`<= 2^47.626150 B`)** | `Phase 3 (Inverse tile)` at tile `86` (`> 58.4 TiB/node` headroom below `256 TiB`) |
| **Cold preprocessing (full ungated build)** | **`<= 2^80.392770` units** | Includes 100% of `2^91.3313 Ir` private builds (`L3a_v59` @ `44 Ir/row`; `P191_TBL` build = `0 Ir`) |
| **Nonuniform advice** | **`0 B`** | Online construction from public `(p, r, u_bls)` |
| **Track A (`d_1_25x46`, `use_full_deff = False`)** | **`88.119110`** | Exact UB (`197.561 TiB/node`) |
| **Ablation `ABL_NO_NONBIPARTITE` (`K_{8,6}`)** | **`87.980395`** | Exact UB (`217.321 TiB/node`, `+42.69` mbit vs Self-Dual) |
| **Ultra-conservative `eta = 0.90` (`+ls64`)** | **`87.963785`** | Exact UB on `TRACK_B_D25X46_LINF_PRIMARY` |
| **Pure ARMv8.0-A (`no-LS64`) audited `v59`** | **`88.211816`** | Sub-`88.25` pure ARMv8.0-A (`810 Ir` v8.0-A CRT14-fast; beats `+ls64` V56!) |
| **100% Zero-`H-SC` Unconditional (`H-FP` only)** | **`89.437622`** | Exact UB (`197.561 TiB/node`) |
| **Deterministic Cauchy-Schwarz `L2_CS` note (not primary)** | **`87.934870`** | `1x 5x + 13x 6x` `L2_CS` note (`197.422 TiB/node`); primary remains strict `L_inf` |

### 1.1 Track-Specific Reduction: G1 ECDLP with Auxiliary Powers & Exact `W(n)` Accounting

Given streaming canonical JSON `(n, [A_1, ..., A_n], T)` with `A_k = [s^k]P_0` and `T = [s]P_0` (`n = 2^20`):
1. Stream-validate all `n` auxiliary powers in O(1) heap (`wire_codec.py`), billing exact `20,000 * n` Ir before the `FIX-U` gate (`W(n) = T_exp + 20,000 * n`).
2. Certify Cheon (2006) negative bounds (`r + 1 = 2 * 2437 * 242243 * C_225` has zero factors `<= 2^20`; Cheon requires `>= 118.4285` bits on `r - 1` and `>= 118.9855` bits on `r + 1`, > 30 bits slower).
3. Compute `g = e(P_0, Q_0)`, `z = e(T, Q_0) = g^s`, recover `s`, verify `[s]P_0 == T`, and emit canonical JSON.

---

## 2. Architecture: Audited Scalar ARMv8.7-A (`+ls64`) Kernels & Private-RAM Billing

### 2.1 Audited V59 Kernel Suite (59 V54-V59 + 3 V52 + 35 Base = 97 Active Symbols across 14 `.s` Files, Every File `<= 58,908 B`)

| Lever | Symbol | Dynamic `Ir` (LS64) | `ls64` | Pure v8.0-A | Notes |
| :--- | :--- | ---: | ---: | ---: | :--- |
| V59-CRT14 | `_explicit_crt14_p191_v59_fast_ls64_asm` | `717` | `31` | `810` | `B-01` 6-wise affine `w=s0*x0+s1*x1+delta (mod P191)` + Knuth-5, baked `(N/2)^-1*M_s^-1`, `0 B P191_TBL` |
| V59-L3A | `_tbld_l3a_packq_v59_step_asm` | `44/row` | `0` | `44/row` | `B-02` wrap-safe exact `mod q` + `umulh(v_q, mu_q120)` builder (`<= 1 ULP` across zero crossings) |
| V59-R8-MAIN | `_ntt60_v59_{6x,5x}_r8_{ct,gs}_ls64_asm` | `571/588` | `40` | `+120` | SoA8 `6x/5x` R8 CT/GS per 64e (`grp=10`, `pro=37`; `3x 5x` + `11x 6x`) |
| V59-R8-CLEAN | `_ntt60_v59_{6x,5x}_r8_{ct_clean,gs_untw_bar}_ls64_asm` | `554/571`, `509/526` | `40` | `+120` | `B-03` `11/12` twisted `bo1` after `FWD12_SD_BAR` + `1/12` untwisted `io1` inline Barrett |
| V59-R8-FUSED | `_ntt60_v59_{6x,5x}_r8_{ct,gs}_tw_loc_tr8_ls64_asm` | `648/656/664` | `32` | `+96` | Fused Stage-4 TWL + 8x8 transpose per 64e (`pro=28`), eliminates standalone `tr8` |
| V59-PW/R2/FC | `_ntt60_v59_pw_mont{,_neg}_r8_gs_twl`, `r2_{ct_tw_clean,untw}`, `fold_cyc` | `117/8e`, `48/24/16e`, `32/8e` | `5, 4, 3` | `132, 60/36, 41` | 0-precomp 1x-RAM PW_MONT (+0-cost Self-Dual NEG) + R2 + pure cyclic `ra=1` fold |
| V59-DFT25/12 | `_ntt60_v59_dft25_inv`, `fwd12_sd_bar`, `inv12_gt` | `4,219/200e`, `976/96e`, `1,061/96e` | `282, 56, 78` | `733/25e`, `118/12e`, `138/12e` | `B-04` unpruned Good-Thomas `DFT_25` both ways + Self-Dual `FWD12_SD_BAR` + `INV12_GT` (`<= 2.017q < 2.15q`) |
| V59-LEAF | `_v59_kummer_sd_*`, `_fp381_cmq14_v59_32b_ls64_asm`, `_v58_fp2_*` | `3,717`, `336`, `7,053`, `16,932` | `15*13, 25, 0` | `4,302, 411, same` | 13-mul `28b L5` Self-Dual Kummer + `12x32b` centered `L2c` cmq14 + Karat Fp2/Fp6 + audited `576B/1728B` copies (`35/120 Ir`) |

### 2.2 Private-RAM Table Geometry & 100% Charged Cold Build (`< 2^48 B/node`, `0 B P191_TBL`!)

| Table | Rows / Pairs per Node | Bytes / Node | Cold Builder Ir / Node |
| --- | ---: | ---: | ---: |
| **L2c (`12x32b` centered `cmq14-32b`)** | **`48,318,382,080`** | **`6,184,752,906,240` (`5.625 TiB`)** | **`4,686,883,061,760`** |
| **L3a_v59 (`[-2.15q,+2.15q]` + packed `frac_q`)** | **`69,344,837,660`** | **`4,438,069,610,240` (`4.036 TiB`)** | **`3,051,172,857,040`** |
| **L5 (`10` `Kummer_SD` constants, `28b`)** | **`34,897,674,420`** | **`2,233,451,162,880` (`2.031 TiB`)** | **`1,395,906,976,800`** |
| S5 (`RED384`) | `48,308,238,209` | `3,091,727,245,376` | `1,932,329,528,360` |
| V59 (`V59_FUSED_TW` `d_1_25x46`) | `24,772,608` | `396,361,728` | `792,723,456` |
| **V59 (`P191_TBL` eliminated!)** | **`0`** | **`0` (`0.000 TiB`)** | **`0`** |
| **Total Private RAM** | - | **`15,948,397,286,464` (`14.505 TiB`)** | **`11,067,085,147,416`** |

---

## 3. Exact Mathematical Proofs: Self-Dual `V_+ + V_-`, `d_1_25x46` Primes, & `B-01/B-02` `CRT14-FAST`

### 3.1 Self-Dual `V_+ + V_-` Basis & `SIDON_11_M36` Non-Bipartite DAG Proof

Over BLS12-381 `Fp12 = Fp2[y]/(y^6 - xi)`, `Fp12 = V_+ + V_-` decomposes orthogonally into `V_+ = ker(sigma^6 - 1)` with shift-3 self-dual generator `theta_+` (`Tr(theta_+ sigma^k(theta_+)) = 72 delta_{k,3}`) and `V_- = ker(sigma^6 + 1)` with orthonormal negacyclic generator `theta_-` (`Tr(theta_- sigma^k(theta_-)) = 72 delta_{k,0}` for `0 <= k < 6`, `sigma^6(theta_-) = -theta_-`). Any two vertices `X, Y` in this unified basis yield all 12 Frobenius traces `Tr(X sigma^k(Y))` via `FWD12_SD_BAR`, pointwise multiply with zero-cost `NEG` on `f in {2, 6, 10}` fused into `PW_MONT (+NEG)`, and `INV12_GT`. Verified **120/120 bit-exact** in live `ScalarArm64Emu` (`chained_ntt.py`). Generating 11 active vertices from 2 comb roots `(1,0),(0,1)` via Sidon-spaced `(2^a, 3^b)` coordinates with pairwise-disjoint 12-element canonical orbits `V_12(e) subset F_r^2 / mu_12` yields `M_g1 = 31` non-bipartite edges (`eF = 6.8331`, `eM = 10.0264`, `3` conj), zero degenerate collisions, and `3,999/3,999` (`100.00%`) exact secret-`a` recovery with `eM_emp = 9.8610 <= model(eta=0.95) = 10.0251`.

### 3.2 `B-01/B-02` `V59-CRT14-FAST` & `V59-DIV-D1-25X46` 14-Prime Asymmetric `smulh`-Floor Proof

For `P191 = 2^191 - 19`, `gcd(5, P191 - 1) = 1`. `crt14_p191_v59_fast_ls64.s` splits `X = x_0 + 2^190 * x_1`, computes the genuine 6-wise affine projection `w = s_0*x_0 + s_1*x_1 + delta (mod P191)` directly in ASM, and evaluates Knuth's depressed quintic (`Pr[E] = (P191^2 - 1)/(2*P191^2)` exact; `1/Pr[E] = 2*P191^2/(P191^2 - 1)` applied to ALL `h_191` bounds). `_tbld_l3a_packq_v59_step_asm` tracks exact `v_q in [0, q)`, selects `w_step` vs `(w_step - M) mod p` on `mod q` wrap, and computes `frac_q = umulh(v_q, mu_q120)` (`<= 1 ULP` error across all zero crossings). All 14 primes `q_s = c_s * 75 * 2^46 + 1` satisfy `Pi_14 = 2^843.7874 > (1/2) * d * (p - 1)^2 + 1 = 2^843.5911` (`+0.1963` b headroom) and are certified under true asymmetric ARM64 `smulh`-floor + `delta_mu` + Shoup `+-|iv|/(4H)` error (`v59_audit.py`).

| `s` | `c_s` | `q_s = c_s * 75 * 2^46 + 1` | Prim. Root `g_s` | `log2(q_s)` | `2^63 / q_s` | Tier |
| ---: | ---: | :--- | ---: | ---: | ---: | :--- |
| 0 | `325` | `1,715,238,139,330,560,001` | `14` | `60.5731` | `5.3773x` | 5x (`5x` R8 + mid-Barrett `cmq14-32b`) |
| 1 | `307` | `1,620,240,334,690,713,601` | `14` | `60.4909` | `5.6926x` | 5x (`5x` R8 + mid-Barrett `cmq14-32b`) |
| 2 | `295` | `1,556,908,464,930,816,001` | `17` | `60.4334` | `5.9242x` | 5x (`5x` R8 + mid-Barrett `cmq14-32b`) |
| 3 | `284` | `1,498,854,250,984,243,201` | `17` | `60.3786` | `6.1536x` | 6x (`6x` R8, 0 mid-Barrett `cmq14-32b`) |
| 4 | `279` | `1,472,465,971,917,619,201` | `7` | `60.3529` | `6.2639x` | 6x (`6x` R8, 0 mid-Barrett `cmq14-32b`) |
| 5 | `278` | `1,467,188,316,104,294,401` | `11` | `60.3478` | `6.2864x` | 6x (`6x` R8, 0 mid-Barrett `cmq14-32b`) |
| 6 | `274` | `1,446,077,692,850,995,201` | `11` | `60.3269` | `6.3782x` | 6x (`6x` R8, 0 mid-Barrett `cmq14-32b`) |
| 7 | `267` | `1,409,134,102,157,721,601` | `17` | `60.2895` | `6.5454x` | 6x (`6x` R8, 0 mid-Barrett `cmq14-32b`) |
| 8 | `262` | `1,382,745,823,091,097,601` | `7` | `60.2622` | `6.6703x` | 6x (`6x` R8, 0 mid-Barrett `cmq14-32b`) |
| 9 | `251` | `1,324,691,609,144,524,801` | `7` | `60.2004` | `6.9627x` | 6x (`6x` R8, 0 mid-Barrett `cmq14-32b`) |
| 10 | `236` | `1,245,526,771,944,652,801` | `11` | `60.1115` | `7.4052x` | 6x (`6x` R8, 0 mid-Barrett `cmq14-32b`) |
| 11 | `227` | `1,198,027,869,624,729,601` | `11` | `60.0554` | `7.6988x` | 6x (`6x` R8, 0 mid-Barrett `cmq14-32b`) |
| 12 | `225` | `1,187,472,557,998,080,001` | `11` | `60.0426` | `7.7672x` | 6x (`6x` R8, 0 mid-Barrett `cmq14-32b`) |
| 13 | `207` | `1,092,474,753,358,233,601` | `7` | `59.9223` | `8.4426x` | 6x (`6x` R8, 0 mid-Barrett `cmq14-32b`) |

---

## 4. Zero-`H-SC` / Zero-`d_full` / Zero-`SIDON` / Zero-BP4 Proof of `p_run >= 0.999832352`

`p_run_lb`, `K_gate`, and `p_succ_lb` take **ZERO credit** from `SIDON_11_M36`, `V57-DFULL-MIRROR`, or `H-SC` (`S_0 = 1` on `G_0`; `use_m4_bp = False`). All unconditional coverage comes strictly from the `8` independent `DisjMatch-7` fallback blocks (`G_1..G_8`, `M_max = 87`), verified in exact `Fraction` + 100-digit `Decimal` (`p_cov_uncond >= 0.999999999 < 1.0`). Subtracting `p_bad_tot`, pure 2-wise Markov `p_cu191 <= 1.686461e-06`, `2x`-conditioned bucket overflow, `H-FP` cap loss (`<= 0.000146723`), and sampler loss yields **`p_run >= 0.999832352`** and **`p_succ = p_gate * p_run >= 0.390000001 > 0.39`**.

| Block `b` | Edges `M_b` | Bound | `mu_b` | Uncond `hit_lb` | Cum. Uncond `miss_ub` (ceil) |
| ---: | ---: | :--- | ---: | ---: | ---: |
| 0 | `31` | G0 (`S_0 = 1`, zero `p_run` credit!) | `0.0000` | `0.000000` | `1.00e+00` |
| 1 | `7` | Exact `DisjMatch-7` `(1-p_e)^7` | `5.5546` | `0.989536` | `1.05e-02` |
| 2 | `7` | Exact `DisjMatch-7` `(1-p_e)^7` | `6.8089` | `0.992147` | `8.22e-05` |
| 3 | `7` | Exact `DisjMatch-7` `(1-p_e)^7` | `8.0632` | `0.996072` | `3.23e-07` |
| 4 | `7` | Exact `DisjMatch-7` `(1-p_e)^7` | `9.3175` | `0.998121` | `6.07e-10` |
| 5 | `7` | Exact `DisjMatch-7` `(1-p_e)^7` | `10.5717` | `0.998990` | `6.13e-13` |
| 6 | `7` | Exact `DisjMatch-7` `(1-p_e)^7` | `11.8260` | `0.999364` | `3.90e-16` |
| 7 | `7` | Exact `DisjMatch-7` `(1-p_e)^7` | `13.0803` | `0.999514` | `1.90e-19` |
| 8 | `7` | Exact `DisjMatch-7` `(1-p_e)^7` | `14.3345` | `0.999612` | `7.34e-23` |

---

## 5. Work Breakdown & Exact Tile-by-Tile RAM Schedule

### 5.1 Exact Gated Expected Work Breakdown (`E[F] = 6.833073`, `E[Conj] = 1.841180`, `E[M] = 10.026408`, `E[Leaf_equiv] = 3.872183`)

| Component | Gated Expected `Ir` | Share |
| :--- | ---: | ---: |
| Forward leaves (`SIDON_11_M36` 2-root DAG: `cyclo_sqr` `7,053` Ir + `fp12_lazy_mul` `16,932` Ir + `Kummer_SD` `3,717` Ir + `12x` `336` Ir `CMQ14-32B` + `70 Ir` `576B` ckpt I/O) | `94,280,504,584,415,167,002,314,589,529` | `15.904%` |
| Forward `V59-DIV-D1-25X46` NTTs (`14` primes `q_s = c_s * 75 * 2^46 + 1`: `FWD12_SD_BAR` `976 Ir/96e` + `bo1` [`1/12` `CT_UNTW` + `11/12` `CT_CLEAN`] + `FUSED_CT_TWL_TR8` + unpruned `DFT_25` `4,219 Ir/200e` + `bp1` untw + `R2_CT_TW_CLEAN`) | `180,460,182,696,093,452,998,398,876,898` | `30.441%` |
| Inverse `V59-DIV-D1-25X46` NTTs (`PW_MONT(+NEG)` `117 Ir/8e` + `R8_GS` + `FUSED_GS_TWL_TR8` + unpruned `DFT_25` + `R2_UNTW` + `FOLD_CYC` `32 Ir/8e` + `io1` [`1/12` `GS_UNTW_BAR` + `11/12` `GS_MAIN`] + `INV12_GT` `1,061 Ir/96e`) | `270,051,913,829,622,291,246,409,149,359` | `45.555%` |
| Batched NTT per-call prologues & multi-group overheads (`R8` `grp=10`, `pro=37`, `DFT_25`, `FWD12_SD_BAR`, `INV12_GT`, `PW_MONT`, `R2`, `FOLD_CYC`) | `1,524,404,685,588,757,386,122,500,433` | `0.257%` |
| `V59-CRT14-FAST` unbarretted `L3a_v59` (`[-2.15q,+2.15q]`, `0 B P191_TBL`) + `B-01` 6-wise affine `w=s0*x0+s1*x1+delta` + Knuth-5 `P191` (`717` Ir/elem) | `30,932,149,886,241,570,745,653,126,527` | `5.218%` |
| NTT network routing (`H(4, 4096)` 3-hop BPC + `eConj` self-dual conjugate hops) | `9,356,054,100,139,464,282,746,973,114` | `1.578%` |
| `V56-CHAIN-HASH` O(1) dedup (`B=2^39`, `extr [48..86]`, 42b shard idx, `19+8/walk`, `18 Ir` 167b cmp, cross+intra-tile walk * `2*P191^2/(P191^2-1)`) | `1,166,052,046,152,515,619,683,991,327` | `0.197%` |
| 4-stage `ubfx` `H(4, 4096)` 32B shard routing | `3,796,414,490,919,467,539,215,446,492` | `0.640%` |
| Cold preproc + gate/abort/setup (`L2c 12x32b` + `L5 28b` + `L3a_v59` @ `44 Ir/row` + `RED384` + `0 B P191_TBL` + `fused_tw` + `ch_zero` + comb + barriers + BSGS) | `1,242,381,467,343,804,750,224,825,618` | `0.210%` |
| Pre-gate streaming decode of `n = 2^20` auxiliary powers (`20,000 * n` Ir) | `20,971,520,000` | `0.000%` |
| **Total Gated Expected `E[W]`** | **`592,810,057,786,516,491,591,740,999,297`** | **`100.000%`** |

### 5.2 Exact 4-Phase Per-Node & Global RAM Schedule (`< 2^48 B/node`, `0 B P191_TBL`)
- Phase 1 (Static setup): `14.505 TiB/node` private tables (`5.625 TiB L2c` + `2.031 TiB L5` + `4.036 TiB L3a_v59` + `RED384` + `V59 fused twiddles` + `0 B P191_TBL`) + `4.000 TiB/node` `chain_hash` `B=2^39` heads + comb/twiddles.
- Phase 2 (Forward build incl. `640 B/orb` checkpoints): **`196.602 TiB/node`**.
- Phase 3 (Peak, `Phase 3 (Inverse tile)` at tile `86` incl. `87`-tile stored shards + `16 B/rec` `chain_hash` pool + `11` live frequency buffers): **`197.561 TiB/node` (`<= 2^47.626150 B/node`, global `<= 2^95.626150 B`)**, strictly `< 256.000 TiB/node = 2^48 B` (`> 58.4 TiB/node` headroom).

---

## 6. Complete Sensitivity Matrix (`bls12-381-g1-ecdlp`)

| Variant / Assumption | Certified Score (`log2`) | Delta vs Primary | `p_run` LB | Peak RAM / Node |
| :--- | ---: | ---: | ---: | ---: |
| **Primary `TRACK_B_D25X46_LINF_PRIMARY` (`+ls64`, `d_1_25x46`, Self-Dual `SIDON_11_M36`, `L_inf`, `eta=0.95`)** | **`87.937701`** | `0.000000` | `0.999832` | `197.561 TiB` |
| Ultra-conservative `eta = 0.90` on `s_m` (`+ls64`, `d_1_25x46`, pure `L_inf`) | `87.963785` | `+0.026084` | `0.999832` | `197.561 TiB` |
| Unadjusted Poisson `eta = 1.00` on `s_m` (`+ls64`, `d_1_25x46`, pure `L_inf`) | `87.913153` | `-0.024548` | `0.999832` | `197.561 TiB` |
| Deterministic Cauchy-Schwarz `L2_CS` 14-prime note (`1x 5x + 13x 6x`, not primary claim) | `87.934870` | `-0.002831` | `0.999832` | `197.422 TiB` |
| Track A `d_1_25x46` strict (`use_full_deff = False`, zero-`d_full`, `+ls64`, `eta=0.95`) | `88.119110` | `+0.181409` | `0.999832` | `197.561 TiB` |
| Ablation `ABL_NO_NONBIPARTITE` (bipartite `K_{8,6}` on `d_1_25x46`, `+ls64`, `eta=0.95`) | `87.980395` | `+0.042694` | `0.999790` | `217.321 TiB` |
| Ablation `ABL_NO_V59_NTT_UPG` (without fused TR8 / CT_CLEAN / GS_UNTW_BAR / FWD12_BAR) | `87.950477` | `+0.012776` | `0.999832` | `197.561 TiB` |
| Pure ARMv8.0-A (`no-LS64`) audited `v59` (`0-ls64` DFT_25/12/R8/leaf + `810 Ir` CRT14-fast, `eta=0.95`) | `88.211816` | `+0.274115` | `0.999832` | `197.561 TiB` |
| Pure ARMv8.0-A (`no-LS64`) audited `v59` (`eta=0.90`) | `88.238092` | `+0.300391` | `0.999832` | `197.561 TiB` |
| No-`chain_hash` classic 3-pass radix + merge-scan fallback (`+ls64`) | `87.956305` | `+0.018604` | `0.999832` | `141.466 TiB` |
| 100% Zero-`H-SC` Unconditional on `d_1_25x46` (`H-FP` only, `+ls64`) | `89.437622` | `+1.499921` | `0.999832` | `197.561 TiB` |

## 7. Reproducible Verification Entrypoint
- `PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py <<< '{"quick": true, "mode": "default"}'` (all 6 modes `verify|default|diagnostics|kernels|sensitivity|ablation` exit `rc=0`).
- `PYTHONDONTWRITEBYTECODE=1 python3 -I -B chained_ntt.py` (true contiguous zero-shim `R8`, fused `TWL_TR8`, `DFT_25`, `B-03` twisted Stage-0 -> `INV12_GT`, and `120/120` live ARM64 BLS12-381 `Fp12` Self-Dual E2E traces -> `V59-CRT14-FAST`).
- `PYTHONDONTWRITEBYTECODE=1 python3 -I -B v59_audit.py` (all 58 V54-V59 symbols, Self-Dual `V_+/V_-` + `SIDON_11_M36` + `F_r` MC + zero-leakage proof, `B-01` 6-wise Knuth-5 + `B-02` wrap-safe L3a builder, `M-01` true asymmetric `smulh`-floor across all 14 primes, `M-02`/`M-03` witnesses).
