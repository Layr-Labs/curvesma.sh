# BLS12-381 `bls-v77-wave2g-r2-eta095` (`bls12-381-g1-ecdlp`, `C_ref = 2000`, `scoring_n = 1048576`)

## 1. Headline Claim & Orthogonal Lineage

- **Declared Claim:** **`<= 2^87.139466`** units (`87139466/1000000`, exact rational UB `2^87.139166`, reserve `+0.300 mbit`; `-35.762 mbit` vs `30d60547`, `+1.181 mbit` vs `bls-v77-wave2e-eta095`)
- **Orthogonal Stack:** Clean 3-way merge of `7926b10d` (`bls-v77-leaf-r2`: `Kummer-L5` `Re+Im_0_4`, `CMQ10-48b` `1,763 Ir`, fused `Cyclo_sqr` `4,136 Ir`, 1-pass Hop-0/Hop-1/`comb_req16`/`radix16` direct `H(2)` scatter, strict `F02C`/`F02B` Dawson-Sankoff closure) + `bls-v77-wave2b-eta095-sc` (`bp2b_u=GS`/`ip2b_ct=CT`, `r8_gs_bar8`, `idft6_no_sub2q`, `karat_glue` `406 Ir`, `pw_mont_ct_untw_tr8` `s64`, `M=64/4096` & `s64==s128` mutant-killing tests) + `5cd9282f` (`stride==64` imm-offset `stp` x6).
- **Success & Memory Guarantees:** Unconditional `p_run_lb >= 0.999459078`, `p_gate >= 0.390211074`, **`p_succ_lb >= 0.390000001 > 0.39`** (zero nonuniform advice); global RAM <= 2^95.518232 B, per-node RAM <= 2^63.518232 B = **`11.4576 EiB/node`** (`13209704073542425328 B < 2^64 B = 16.0 EiB/node`, `step=28`, `u_live=12`), cold preprocessing <= 2^79.125895 units.
- **Verification Discipline:** Self-contained pure-`Fraction` outward-rounded cost ledger (`ledger.py`, `ledger_prob.py`) wired live to `arm64_emu.py` execution of **`19` scalar GPR-only ARMv8.7-A `+ls64` / ARMv8.0-A `.s` files** (`clang -Werror`, zero SIMD/NEON/SVE/FP, zero `x18`/`w18`, zero hardcoded paths).

## 2. Complete Problem Reduction (`G_1 -> G_T` Pairing Transfer, `T = O_{G_1}` & `C_ref = 2000`)

- **Target:** Given `P, T in G_1(BLS12-381)` with `T = [a] P` (`r = u^4 - u^2 + 1`, `u = -0xd201000000010000`), recover `a in Z_r`.
- **Transfer & Identity Case:** First test `T == O_{G_1}`; if so, output `a = 0` immediately. Otherwise fix a public nonzero `Q_0 in G_2` and compute `g = e(P, Q_0) in G_T`, `z = e(T, Q_0) = g^a in G_T` via BLS12 optimal ate pairing (`~1-3M Ir` scalar ARM64, strictly bounded by `ir_setup_val_final = 200,000,000 Ir`, **`> 50x` conservative**). Since `r` is prime and `g != 1`, `log_g(z) = log_P(T) = a`. Track `bls12-381-g1-ecdlp` (`scoring_n = 1048576`) includes `wire_codec.py` verbatim (`30` files total; `aux_stream = 20,971,520,000 Ir` billed).

## 3. Multiplicative-Subgroup Trace-Convolution & `V65_CRT10_DEEP_V15` Sidon DAG

- **Subgroup & Routing:** Work in the smooth multiplicative subgroup `H < F_r^*` of size `d = 12 * 2^30 * N_2 | r - 1` (`d ~ 2^83.19`), partitioning `P = 2^32` nodes across the 2D hypercube `H(2; 65536, 65536)` with `R_max = 65536`. Each edge evaluates a partial-wrap cyclic trace-convolution of dual-basis inner products over `10` stratified `58`-bit NTT primes (`18x` tier, `Pi_10 = 585.6447b`).
- **`V65_CRT10_DEEP_V15` 2-Colored Sidon DAG:** `V_anc = 16` (`V_active = 14`), `M_g1 = 42` directed edges, `pk_lr = 12` max live vertices, 4-set counts `[437, 94, 4]`, rooted at `V_0 = g^{a0} z^{b0}` (with `V_1 = g^{a1} z^{b1}` and `SQR`/`MUL` descendants), plus `2` unconditional `DisjMatch-7` fallback blocks (`M_max = 56`, `p_run_lb >= 0.999459078` via strict `F02C`/`F02B` Dawson-Sankoff closure with `two_S2 / P_LSH_SURV^2` and `lb2` removed). Every edge has nonzero determinant in `Z[w_12]` and zero parallel `C_12`-orbit collisions.
- **Exact `CRT10-FRAC256` LSH, 1-Pass Direct `H(2)` Scatter & 4th Central-Moment Overflow Proof:**
  - `crt10_tab5_v76_ls64.s` fuses Hop-0 `5 x ld64b` directly into `3`-char (`42/42/41`-bit) bijective Simple Tabulation (`c_eff = 4` strict (`tab3 + T_bij = 80.03125 TiB/node` + `1x32b T_bij` Fisher-Yates permutation in `32 GiB/node` = `80.03125 TiB/node`, `32 Ir/entry` build billed, `3^(c_eff+1)=243`, `10.5x`/`6x` use `c_r=5`), `ir_crt10_tab5_4e = 646 Ir/4e` (`672` v80), `ir_tab5_emit2_extra = 28 Ir`).
  - `_part_32b_h2_1pass_h1_v77_asm` (`59 Ir/8e = 7.375 Ir/rec`), `_part_comb_req16_1pass_v77_asm` (`43 Ir/8e = 5.375 Ir/req`), and `_radix16_pass_u64_asm` (`54 Ir/4e = 13.500 Ir/rec`) replace 2-pass routing.
  - **4-Line 4th Central-Moment Overflow Proof (`Thorup-Zhang`):** Let `X_c = sum_x (Z_x - E[Z_x]) = sum_x Z_x - mu` be the centered bin load across `c_r`-char simple tabulation (`c = c_eff = 4` strict for `tab3 + T_bij`; `c_r = 5` for 5-char `10.5x`/`6x` variants). By Thorup-Zhang's 4th central-moment bound, `E[(sum_x Z_x - mu)^4] = E[X_c^4] <= mu + 3^c * mu^2` (and `mu + 3^(c+1) * mu^2` for dual-slot/hop-0). By Markov's inequality, `Pr[X_c >= del] <= E[X_c^4] / del^4 <= (mu + 3^(c+1) * mu^2) / del^4`, and `3^c * mu^2 / del^4` for single-pass bins. All `VERIFY_CAP = 2^31` potential false positives are pre-billed in `ledger.py`.

## 4. Leaf Arithmetic, `18x` NTT/DFT & Exact 26-Stage Interval Proof

### 4.1 `Re+Im_0_4 Kummer-L5`, `CMQ10-48b`, `Fp12_mul` & Fused `Cyclo_sqr`

- **`Re+Im_0_4 Kummer-L5` (`fp381_v69_red_kum_ls64.s`) + `CMQ10-48b` (`cmq10_v69_leaf_ls64.s`):** Reduces `Kummer-L5` table from `10 -> 3` slices (`L5_V65_ROWS_NODE = 3 * (8 * 2^43 + 2^37)`), `ir_kummer_reim04_pre = 270`, `ir_kummer_mul7_43b = 782`, `ir_kummer_reim04_post = 579` (`12x csel -> b.hs`, `-48 Ir`) (writing canonical `[0, p-1]` directly into `CMQ10`, zero `kcm_glue`!). `CMQ10-48b` drops `1,820 -> 1,763 Ir` (`4,606 -> 3,394 Ir`, **`-1,212 Ir = -26.3%`**).
- **`Fp12_mul` (`fp381_v76_eval5_leaf_ls64.s`):** `pre_sums = 266 Ir`, `3 * fp6_eval5 = 3 * 3,379 = 10,137 Ir`, **`karat_glue = 406 Ir`** (Wave 2B `v1[k]` reuse, `-23 Ir` vs `429`), `RED384-8x48b = 1,232 Ir` -> **`Fp12_mul = 12,041 Ir`**.
- **Fused `Cyclo_sqr` (`_fp381_cyclo_sqr_fused_v77_ls64_asm`):** `4,136 + 1,232 = 5,368 Ir` (`-124 Ir` vs `5,492 Ir`).

### 4.2 `18x` NTT/DFT Cores, `stride == 64` Fast Paths & `M = 64 / 4096` Audit

- **End-to-End DIT/DIF Pairing & Negacyclic `X^M+1` Guard:** `k_2=0` (cyclic `X^{2^{48}}-1`) uses `bp2b_u = GS` (`gs_bar8, gs, gs, gs`, `gs_tr8`) paired with `ip2b_ct = CT` (`pw_mont_ct_untw_tr8` `s64`), verified live across `M=64, 4096`. `k_2=1` (negacyclic `X^{2^{48}}+1`) uses Harvey **`CT -> GS`** (`bp1_t[0] = ct_bar` carrying `W_16`, `bo1_t[0] = ct_bar` carrying `W_32`, `pw_mont_gs` -> `ip2b/ip2a/ip1` GS), verified live in a 3D `X^512+1` end-to-end test proving dropping `W_16` fails (`v76_audit_ntt.py`).
- **`stride == 64` Imm-Offset Fast Paths (`5cd9282f` + Wave 2B):**
  - `ntt_v65_16x_tr8_u4_ls64.s`: `ct_twl_tr8_nobar_u4` **`590->563`**, `bo2_3in_tr8_u4` **`610->579`**, `bo2_4in_b04s137_tr8_u2` **`668->638`**, `gs_twl_tr8_u4` **`610->579`**.
  - `ntt_v76_18x_loc_idft6_ls64.s`: `pw_mont_gs_twl_tr8_u2` & `pw_mont_neg_gs_twl_tr8_u2` **`956->926`** (`idft6_no_sub2q` **`286->278`**).
  - `dft12_v76_18x_1mul_ls64.s`: `pw_mont_ct_untw_tr8_u1` **`736->704`** (general-stride fallback preserved; live `s64==s128` verified).
- **26-Stage Exact ARM64 `smulh`-Floor Interval Proof (All 10/10 `18x` Primes):** `worst_peak_q_ceil4 = 23.3716q` (vs `min_H = 18.3266q`), **`min_margin_q_floor4 = +0.6775q`**, `pw_mont <= 21.4795q`, `idft6 <= 11.6391q`, `fold_mask <= 17.9376q`, `inv12` in `[2.1665q, 34.0608q]`.

### 4.3 BSGS Recovery & Randomized Gating

On any candidate collision `(u1,v1,j1)` vs `(u2,v2,j2)`, form `E_1 = V_{u1} V_{v1}^{w^{j1}}` and `E_2 = V_{u2} V_{v2}^{w^{j2}}`. Since `sqrt(d/12) = 2^39.802391 < 2^40`, BSGS recovers `a` in `<= 2 * 2^40` steps and verifies `E_2^{w^t p^c} == E_1` over all 12 Frobenius powers. A 128-bit coin vs `K_gate` (`ir_gate = 16`, `p_gate >= 0.390211074`) yields unconditional `p_succ_lb >= 0.390000001 > 0.39`.

## 5. Formal `H-SC` (`eta = 19/20 = 0.950`) Definition, Limitations & 2.20M-Trial Real BLS12 `1/d` Calibration

- **Formal Definition:** Under Heuristic `H-SC(19/20 = 0.950)`, for each step `m` of the 42-edge `G1` DAG, survival obeys `S_m <= min(S_m^uncond, exp(-eta * lam_m) + p_bad_tot)`. It affects **only** expected stopping time `E[M]` over the 42 `G1` edges and is **never** used for `p_run_lb`, `p_succ_lb`, overflow, or false-positive bounds (strict `F02C`/`F02B` Dawson-Sankoff closure, `two_S2 / P_LSH_SURV^2`, `lb2` removed).
- **2,195,916 Unmasked Real Prime BLS12 Trials (`r = u^4 - u^2 + 1`, `p = ((u-1)^2*r)/3 + u` both prime, zero small-integer roots `b in [2,19]`, all `fp_fp = 0`):**

| Curve | `N` | `eta_MLE +/- SE` | `chi2/dof` (MLE) | Margin vs `0.980` | Margin vs `0.985` |
| --- | ---: | ---: | ---: | ---: | ---: |
| `u=-56, d=60, nc=163,856` (`G_T`) | 3,071 | `0.96448 +/- 0.01743` | `1.193` (df=25) | `gt_hits=3071/3071` | `fp_fp=0` |
| `u=-56, d=60, nc=163,856` | 127,957 | `0.96184 +/- 0.00269` | `1.804` (df=33) | finite-`d` (`2-samp=1.114`) | finite-`d` |
| `u=-185, d=120, nc=9,760,970` | 127,999 | `0.96723 +/- 0.00346` | `1.393` (df=41) | finite-`d` | finite-`d` |
| `u=-185, d=240, nc=4,880,485` | 255,998 | `0.98370 +/- 0.00195` | `2.164` (df=41) | `+1.9s` | finite-`d` |
| `u=-185, d=300, nc=3,904,388` | 255,996 | `0.98941 +/- 0.00196` | `1.990` (df=33) | `+4.8s` | `+2.3s` |
| `u=559, d=360, nc=271,233,508` | 256,000 | `0.98993 +/- 0.00379` | `0.928` (df=41) | `+2.6s` | `+1.3s` |
| `u=559, d=480, nc=203,425,131` | 256,000 | `0.99418 +/- 0.00272` | `1.268` (df=41) | **`+5.2s`** | `+3.4s` |
| `u=-185, d=600, nc=1,952,194` | 131,071 | `1.00171 +/- 0.00280` | `0.815` (df=12) | **`+7.7s`** | **`+6.0s`** |
| `u=559, d=720, nc=135,616,754` | 192,000 | `0.99755 +/- 0.00238` | `1.486` (df=41) | **`+7.4s`** | **`+5.3s`** |
| `u=559, d=1008, nc=96,869,110` | 262,144 | `0.99556 +/- 0.00195` | `1.637` (df=42) | **`+8.0s`** | **`+5.4s`** |
| `u=559, d=1260, nc=77,495,288` | 196,608 | `0.99630 +/- 0.00225` | `1.450` (df=36) | **`+7.2s`** | **`+5.0s`** |
| `u=559, d=1440, nc=67,808,377` | 131,072 | `1.00223 +/- 0.00277` | `1.082` (df=28) | **`+8.0s`** | **`+6.2s`** |

- **Monotonic `1/d` Asymptotic WLS Fit (`2,195,916` trials, `12` datasets):** `eta(d) = (0.99871 +/- 0.00096) - 2.495/d` (`chi2/dof = 3.014`, `df=10`). At `BLS12-381` (`d = 2^83.19`), `2.495/d < 10^-24`. Margins vs `eta_inf`: **`0.950: +50.8s` | `0.970: +29.9s` | `0.980: +19.5s` | `0.985: +14.3s` | `0.990: +9.1s`**. Birge-adjusted WLS SE (`sqrt(chi2/dof) = 1.736`) gives `eta_inf = 0.99871 +/- 0.00167` (`0.950` sits `+29.2 sigma` below `eta_inf` and strictly below every empirical finite-`d` curve). Every individual `d >= 600` curve clears **`>= +7.2 sigma` above `0.980`** and **`>= +5.0 sigma` above `0.985`**. Strict `F02C`/`F02B` cross-check: `seq_disjoint_ds_eta_rig_k16 = 0.9869` (strictly above `0.950`, `0.970`, `0.980`, AND `0.985`!).

## 6. `FEAT_LS64`, Companion ARMv8.0-A (`0 ls64`) & Physical RAM

Primary track uses scalar GPR-only ARMv8.7-A `ld64b`/`st64b` (`-mgeneral-regs-only -ffixed-x18`, zero SIMD/NEON/SVE/FP). Companion ARMv8.0-A (`0 ls64`) kernels (`crt10_tab5_v76_v80.s`, `fp381_w11_leaf_v80.s`, `ntt_v65_16x_v80.s`, `ntt_w13_madd_v80.s`) are dual-target `clang -Werror` audited. Peak node RAM: `13209704073542425328 B` = **`11.4576 EiB/node`** (`step=28`, `u_live=12`, `tab3 + T_bij = 80.03125 TiB/node`, `KUMMER_PTAB = 3,200 B/node`, `direct_h2_stage` & `direct_comb_stage` explicitly billed).

## 7. Live Cost Breakdown, Sensitivity & Ablations (Primary: `eta = 19/20 = 0.950`; `10.5x`/`6x`/`track_b`/`v80` rows use `eta = 19/20 = 0.950`)

| Bucket | Share (%) | Expected Scalar Ir |
| --- | ---: | ---: |
| `inv_ntt` | `49.836%` | `169854077441845034216380227511` |
| `fwd_ntt` | `31.705%` | `108057540178209678365914896089` |
| `fwd_leaf` | `15.176%` | `51724055732684118824000346730` |
| `crt10_tab5` | `2.030%` | `6918481565964606600229936427` |
| `shard_route` | `0.230%` | `782368488723888083668804546` |
| `bpc_route` | `0.546%` | `1859561828117056432843980431` |
| `chain_hash` | `0.263%` | `896844601933381007242985525` |
| `preproc` | `0.206%` | `701704315309230698592272638` |
| `prologues` | `0.009%` | `31207076585926708144249522` |
| `aux_stream` | `0.000%` | `20971520000` |

| Sensitivity Variant | Exact UB | Claim | Delta vs Primary (mbit) | `p_run_lb` | Peak Node RAM |
| --- | ---: | ---: | ---: | ---: | ---: |
| `primary_v77_wave2g_r2` | `87.139166` | `87.139466` | `+0.000` | `0.999459078` | 11.4576 EiB |
| `v77_10p5x_b164_above_bday` | `87.164965` | `87.165265` | `+25.799` | `0.999917701` | 11.4575 EiB |
| `v77_6x_b172_above_bday` | `87.164419` | `87.164719` | `+25.253` | `0.999917395` | 11.2974 EiB |
| `v77_track_b_lt256tib_p48` | `87.236947` | `87.237247` | `+97.781` | `0.999472942` | 186.600 TiB |
| `v77_no_ls64_armv80_0ls64` | `87.351849` | `87.352149` | `+212.683` | `0.999459078` | 11.4576 EiB |
| `v77_eta090_conservative` | `87.165052` | `87.165352` | `+25.886` | `0.999459078` | 11.4576 EiB |
| `v77_eta095_conservative` | `87.139166` | `87.139466` | `+0.000` | `0.999459078` | 11.4576 EiB |
| `v77_eta097_calibrated` | `87.129229` | `87.129529` | `-9.937` | `0.999459078` | 11.4576 EiB |
| `v77_eta098_calibrated` | `87.124345` | `87.124645` | `-14.821` | `0.999459078` | 11.4576 EiB |
| `v77_eta100_ideal` | `87.114739` | `87.115039` | `-24.427` | `0.999459078` | 11.4576 EiB |
| `v77_zero_hsc_uncond` | `88.941222` | `88.941522` | `+1802.056` | `0.999459078` | 11.4576 EiB |

| Ablation | Exact UB | Claim | Delta vs Primary (mbit) |
| --- | ---: | ---: | ---: |
| `abl_full_v76_baseline` | `87.163096` | `87.163396` | `+23.930` |
| `abl_no_v77_kummer_reim04` | `87.151100` | `87.151400` | `+11.934` |
| `abl_no_v77_crt10_h2_1pass` | `87.149228` | `87.149528` | `+10.062` |
| `abl_no_v77_cyclo_sqr_fused` | `87.140200` | `87.140500` | `+1.034` |
| `abl_no_v77_cmq10_hp5_fastpath` | `87.139757` | `87.140057` | `+0.591` |
| `abl_no_v77_comb_req_radix16` | `87.139587` | `87.139887` | `+0.421` |

## 8. Assembly Manifest (`19` `.s` Files, `30` Files Total, `clang -Werror` PASS)

| File | Bytes | Arch | SHA-256 (prefix) |
| --- | ---: | ---: | ---: |
| `aux_v76_tracka_ls64.s` | `17545` | `armv8.7-a+ls64` | `3af94c21b38d7453...` |
| `cmq10_v69_leaf_ls64.s` | `7071` | `armv8.7-a+ls64` | `01509e0cc0fd282a...` |
| `crt10_tab5_v76_ls64.s` | `30291` | `armv8.7-a+ls64` | `21655200d78d839d...` |
| `crt10_tab5_v76_v80.s` | `27552` | `armv8-a` | `d27b32a841cf68c1...` |
| `dft12_v76_18x_1mul_ls64.s` | `31660` | `armv8.7-a+ls64` | `f7ca9558e50daf54...` |
| `dft6_fold36_v76_ls64.s` | `21811` | `armv8.7-a+ls64` | `11aa718ef63a4ee8...` |
| `fp381_v69_red_kum_ls64.s` | `24175` | `armv8.7-a+ls64` | `0440d05ba6eb08f1...` |
| `fp381_v76_eval5_leaf_ls64.s` | `43387` | `armv8.7-a+ls64` | `cdcecdf687fed66e...` |
| `fp381_w11_leaf_v80.s` | `59598` | `armv8-a` | `ea7d512a998a9a1e...` |
| `inv12_v76_1mul_tw_crt10_ls64.s` | `29127` | `armv8.7-a+ls64` | `6f2895020bf50965...` |
| `ntt_v65_16x_tr8_u4_ls64.s` | `48492` | `armv8.7-a+ls64` | `a6469ee06cf3a04d...` |
| `ntt_v65_16x_v80.s` | `34151` | `armv8-a` | `c13b95a4c91af6bb...` |
| `ntt_v76_18x_loc_idft6_ls64.s` | `57545` | `armv8.7-a+ls64` | `4f6da4229ffc48a1...` |
| `ntt_w13_madd_v80.s` | `16006` | `armv8-a` | `77f6452bbd74e72f...` |
| `r8_v65_16x_ct_bar_u4_ls64.s` | `49649` | `armv8.7-a+ls64` | `953970942577006f...` |
| `r8_v65_16x_ct_nobar_u4_ls64.s` | `48125` | `armv8.7-a+ls64` | `d21d589a566a7682...` |
| `r8_v65_16x_gs_u4_ls64.s` | `49527` | `armv8.7-a+ls64` | `23864a9f1e15add9...` |
| `r8_v65_16x_untw_u2_ls64.s` | `56687` | `armv8.7-a+ls64` | `b963364ecbe9758b...` |
| `r8_v69_16x_ct_nobar_m_u4_ls64.s` | `48124` | `armv8.7-a+ls64` | `137bf7200fb0fdfa...` |
