# BLS12-381 `bls-v94-fold-eta0995` -- Self-Contained Proof & Audit Certificate (bls12-381-g1-ecdlp)

- **Author:** `Oli Freuler` (`odinfree`) | **Track:** `bls12-381-g1-ecdlp` (`C_ref = 2000`, `scoring_n = 1048576`)
- **Declared Claim:** **`<= 2^87.060591`** units (`87060591/1000000`, exact rational UB `2^87.060591`, `CLAIM_RESERVE_NUM = 0`, `-1.169 mbit` vs Wave 7 `87.061760`, `-2.491 mbit` vs `07ef7e11` `87.064251`, `total_bytes=1025782`)
- **Topology & Memory:** `P = 2^31` nodes on `H(2; 65536, 32768)`, per-node peak `2^63.991886 B` (`15.9103 EiB < 16.0 EiB`, `TAB3_B156` w/ `2*P1`, `RED384-7x50+T49`, `48b-L5`, `L2C-48b-Fused-T7`, and `512 MiB` Pure-R8 tile scratch all guarded), global `2^94.991886 B` (`<= 2^100 B`), cold preprocessing `2^78.783378 units`
- **Success Probability (`FIX-U` Gate, Unconditional):** `p_run_lb >= 0.999322743`, `p_gate_lb >= 0.390264310`, `p_succ_lb >= 0.390000001 > 0.39` (`K_gate = 0x63e85ca0767ecfa2a2dadda4a5e4759d`, `ir_gate = 16`, `VERIFY_CAP = 18*2^27`; zero nonuniform advice, zero passive-wire triggers, zero >64b addressing, zero unbilled hashing; `H-SC` strictly excluded from `p_run_lb`/`p_succ_lb`)

## 1. Challenge Reduction & Auxiliary-Input Handling

Given `G_1`, target `T = [s] G_1` (`1 <= s < r`), and auxiliary powers `A_i = [s^{i+1}] G_1` (`i = 0..n-1`, `n = 1,048,576`), recover canonical 32-byte `s` under `W(n)` (`aux_stream = n * 20,000 = 20,971,520,000 Ir` streaming scan of `A_1..A_n` via `wire_codec.py`, `< 64 KiB` RAM). Reject `T = O_{G_1}`, off-curve, cofactor, and duplicate-key inputs. Transfer via `g = e(G_1, G_2)`, `z = e(T, G_2) = g^s`, solve `g^s = z` in `G_T` (`1 <= s < r`), and verify `[s] G_1 == T` (`ir_setup_val_final = 200,000,000 Ir`). Normalized by `C_ref = 2,000` (`+3.321928` bits vs FAPI).

## 2. DAG `L24`, Projective Scaled-Set Uniqueness, Comb & Exact RAM

- **1-Mul 14-Node Sidon DAG `L24` (`L24_SZD1_M33_1MUL_CORE`, `M_g1 = 33`, `n_fb_blocks = 2`, `M_max = 47`):** Roots `V_0 = g^{a0} z^{b0}` (`[1,0]`) and `V_1 = g^{a1} z^{b1}` (`[0,1]`). Zero 1-parameter `O(d)` ratio collisions, `0` order-1 collisions, **`scaled_4set_dups == 0`**, **`scaled_3set_dups == 0`** across all `304` unique 4-sets and `106` unique 3-sets (enforced fail-closed in `ledger_prob.py::exact_4set_census()`), exact `55` deterministic `mu_6` pointwise collisions explicitly billed in `fp_cap_loss_ub`. Census `end_c1_c2_c3 = [243, 56, 5]`, `eF = 6.5876`, `eConj = 2.2404`, `eM = 10.3125`.
- **Comb, `H(2)` Routing & 128-bit 2-Universal Dietzfelbinger Chain-Hash:** 255-bit exponentiation uses `3` distributed windows + `1` local window (`W = 39`). Bucket hashing uses the 5-op 128-bit 2-universal Dietzfelbinger hash (`_chain_hash_probe_insert_v81_tracka_asm`, `ch_base=63`, `walk=9`), fixing the old 64-bit `F3` collision bug with **`Pr[bkt(u) == bkt(v)] <= 258 / (128 * 2^57)`**.
- **Exact Per-Node RAM (`15.9103 EiB < 16.0 EiB`):** `TAB3_B156 = 4644337115987968 B` (`4325376.0002 GiB`, `2*P1` guarded), `L2C-48b-Fused-T7 = 0.2500 EiB` (`8*2^48`, exact `max_row < 2^48`), `L5-48b = 0.3750 EiB` (`3*8*2^48`), `RED384-7x50+T49 = 0.4688 EiB` (`7*2^50 + 2^49 + 32768`), `V81_IDFT6_TW8` twiddles, and `PURE_R8_TILE_SCRATCH_BYTES = 512 MiB` all billed inside `peak_node_bytes` (`step = 16`, `u_live = 9`).

## 3. Inline Theorems: Covariance-Free `2x sig2` Hinge-Q2 (`G = W/32`), 4th-Moment Simple Tabulation & `CRT10-FRAC256`

**Theorem 1 (Covariance-Free `2x sig2` Hinge-Q2 Tail Bound with Zero-Half-`p` Widening).** Let `X_i = (C_i - E_i)` be the CRT10 fractional-reconstruction error for vertex `i in {1,2}` under run-wide uniform DC shift `c_0 in [0, p)` (live-verified by `_verify_wsd6_dc_shift_toy`, `unique_shifts == 1`, `max_d_ulp <= 18`). With Zero-Half-p Fused-`T_7`, `|xc| <= (p-1)/2 + 2^335 < (BLS_P + 2^336)/2`, so `Var(X_i) <= d * (BLS_P + 2^336)^2 * 2^384 / (144 * Pi_10^2)`. By Cauchy-Schwarz without assuming independence, `E[(X_1 - X_2)^2] <= 2(E[X_1^2] + E[X_2^2]) <= 4 * d * (BLS_P + 2^336)^2 * 2^384 / (144 * Pi_10^2)`. For bucket width `W = 2^(192 - b_key) = 2^36` (`b_key = 156`), guard denominator `gd = 32` (`G = W/32 = 2^31`, `G_eff = G - 18`, `0`-extra-insn `ubfx #31,#5 / cmp #31` in `_crt10_tab3_b156_d32_h2_v93_{ls64,v80}_asm`), and uniform wrap distance `U ~ Uniform[0, W)`, conditioning on `|X_1 - X_2| = t` yields `Pr[miss] = E[min(1, max(0, (t - G_eff)/W))] <= E[t^2] / (4 * W * G_eff)` (maximized at `t = 2 * G_eff`). Reserving `TV <= 2^-156` yields `1 - P_LSH_SURV - 2^-156 > E[(X_1-X_2)^2] / (4 * W * G_eff)`, verified in exact integers by `ledger_prob.py::_assert_cheb_exact()` at `c = [272,271,251,226,187,180,177,166,165,163]` (`Pi_10 = 2^582.4074`, `P_LSH_SURV = 1344/1345 >= 489/490`).

**Theorem 2 (4th-Moment Bound for Simple Tabulation).** For `h(x) = XOR_{j=0}^{c-1} T_j[x_j]` (independent uniform `T_j : Sigma -> F_2^w`), target `y`, subsets `S_x` (`q_x = |S_x|/2^w`, `mu = sum q_x`), `Z_x = 1[y^h(x) in S_x]`, and `X_c = sum_x (Z_x - q_x)`: `E[(sum_x Z_x - mu)^4] = E[X_c^4] <= mu + 3^c * mu^2`. *Proof.* Expanding `E[X_c^4]`, 3-wise independence zeroes all `3+1` and `2+1+1` terms. Terms with 1 distinct key contribute `sum q_x(1-q_x)^4 <= mu`; pairs of distinct keys (`2+2`) contribute `<= 3 * mu^2`. For 4 distinct keys, every coordinate `j in {0,...,c-1}` must pair into two equal pairs (else some table row appears once and zeroes the expectation by independence), yielding at most `3^c - 3` partitions `(A,B,C)`. On each, 3-wise independence gives `|E[prod_i (Z_i - q_i)]| <= sqrt(q_1 q_2 q_3 q_4)`; applying Cauchy-Schwarz across the bipartition and `Tr((M^T M)^2) <= (Tr(M^T M))^2 = mu^2` bounds the sum by `(3^c - 3) * mu^2`. Adding `mu + 3 * mu^2` completes the proof.

## 4. `H-SC(199/200 = 0.995)` Calibration (48-Curve `L24` Pool, `N = 9,896,396`, `triv_55_ok=20/20`)

- **Strict Separation:** `H-SC(eta)` (`eta = 199/200 = 0.995`) enters ONLY expected stopping time `E[M]`; `p_run_lb >= 0.999322743` and `p_succ_lb >= 0.390000001 > 0.39` are 100% unconditional.
- **48-curve Real-Prime BLS12 `L24` Pool (`28` prior + `20` new curves executed on a separate Linux x86_64 host, `N_new = 6,193,152`, `N_combined = 9,896,396`, `triv_55_ok=20/20`):**
  - `WLS 1/d ALL (k=48, N=9,896,396)`: `eta_inf = 0.999646 +/- 0.000418` Birge (`chi2/dof = 66.671/46 = 1.4494`, slope `-10.575 +/- 0.156`, **`+11.11 sigma` vs `0.995`**)
  - `WLS 1/d NEW (k=20, N=6,193,152)`: `eta_inf = 0.999541 +/- 0.000735` Birge (`+6.18 sigma` vs `0.995`)
  - `WLS 1/d HAZARD (k=34, N=7,471,104)`: `eta_inf = 0.999363 +/- 0.000623` Birge (`+7.00 sigma` vs `0.995`)
  - `HAZARD d>=5412 (k=25, N=4,063,232)`: `0.998037 +/- 0.000542` Birge (`chi2/dof = 1.1939`, **`+5.60 sigma` vs `0.995`**)
  - `HAZARD d>=10500 (k=17, N=1,769,472)`: `0.998802 +/- 0.000819` Birge (`chi2/dof = 1.1846`, **`+4.64 sigma` vs `0.995`**)
  - `NEW d>=5412 (k=17, N=3,571,712)`: `0.998010 +/- 0.000654` Birge (`chi2/dof = 1.5289`, **`+4.60 sigma` vs `0.995`**)
  - **Finite-Size Transparency Disclosure:** Constant-IVW `HAZARD d>=1440 (k=34, N=7,471,104)` yields `0.996407 +/- 0.000550` Birge (`chi2/dof = 2.2710`, `+2.56 sigma` vs `0.995`) solely because the `1/d` finite-size term `-10.575/1440 = -0.00734` pulls down `d=1440..3900` (predicted `0.99230`, observed `0.99222`, `z=-0.08`). At BLS12-381 `d ~ 2^83`, that term is `~1e-24`.
- **Reproducibility Receipts (SHA-256):** `sim_hsc_l24_v2.c` `4ba939772423affa3236f26f2d4561ed7f0161c66aebde1f172384aad5e398b9`, `run_l24_5m.sh` `ede2e299f47509cd722cc53b8e49572ce31ead92828d3e35a8d647adf20b224d`, `analyze_l24_5m.py` `aa76f759aeabbee870b3de517b8dca792667ff0a88a3048d9ad1d2c4c12774f4`, `l24_hsc_5m_raw.log` `2e9d8dfb81f529c9e664bff343e3abb3181c14365235985a6fc25ec5fe884c4a`.
- **Sensitivities:** `eta=0.990` (`87.063031`), `eta=0.994` (`87.061078`), `eta=0.995 primary` (`87.060591`), `eta=0.996 unrecommended` (`87.060105`), `no_ls64 = 87.346961`, `zero_hsc_uncond = 88.659321`.

## 5. Wave 7 Kernel Upgrades (`ALL-CT ip2b` + `G = W/32`) & Live-Emulated Audit

1. **ALL-CT `ip2b` Inverse NTT (`ntt_v81_18x_loc_idft6_ls64.s`, `inv12_v76_1mul_tw_crt10_ls64.s`):** Replaces `ip2b`'s 4 Gentleman-Sande DIF stages (`pw_mont 919` + `3*gs 2191.2` + `ct_untw_m1 658/128e`) with an **ALL-CT Radix-8 DIT pipeline** using `_ntt60_v90_20x_pw_mont_ct_untw_tr8_u4_ls64_asm` (**`698 Ir/64e`**, `pro=37`, zero Barrett, both `sgn=+1` and `sgn=-1` via negated input `B`, `|v|/q < 3.6q`) + 3 CT stages + `_ntt60_v90_20x_bp2b_nomov_nobar_m_u8_ls64_asm` (**`526 Ir/64e`**, `pro=26`, `pol=-1`). Exact `rev8(IDFT)` invariance verified bit-for-bit on full `512`-pt (`8^3`) cyclic convolutions (`allct_ip2b_512pt_conv_ok = True`). Zero extra RAM, zero extra twiddles.
2. **Retained Wave 6 Sound Core:** `RED384-7x50+T49` (`11,566 / 4,928 Ir`), `48b-L5` Zero-Half-p Fused-`T_7` `CMQ10-48b` (`2,619 Ir`, widened `(BLS_P + 2^336)^2`), Pure-R8 `m_blocks = 32` bottom stages (`2,127 / 2,195 Ir/256e`, `+512 MiB` billed), per-lane `Zero-F2` zero-`lsl` (`st64b x20`) fused-fold `idft6_tw8` (`_ntt60_v94_idft6_nolsl_fold_u2_ls64_asm`: `837 Ir/96e` Seg 4 fast path + 5-segment integer billing + `_ntt60_v94_fold_sub2_surv_ls64_asm` Pass 3 + 2-alpha `CRT10` absorption `alphas_2`/`alphas_m1`, `CRT10_CONST_BYTES_NODE = 960 B`, `max |da| <= 18 ULPs`, `Seam B` intact, NOT constant-`d9` `idft6_v79`), and 128b Dietzfelbinger chain-hash.
3. **26-Stage 10-Prime Joint-DP (`c = [272,271,251,226,187,180,177,166,165,163]`, `G = W/32`, `B=146 (119B+27b)`, `U=30`):** Full explicit polarity freedom across ALL 8 bottom stages (`bo1_u/t_bot`, `bp1_u/t_bot`, `bp2a_u/t_bot`, `ip2a_ct_bot`, `io2_bot`) + `ip2b`/`ip2b_bot` + `bp2b`/`ip1`/`io1` (`min_margin_q_floor4 = 0.4167q >= 0.40q`, `dc_pad_q = 0.5q`, `Bug A = Bug B = True`).

## 6. Integer Cost Breakdown, Sensitivity & Ablations

| Bucket | Share (%) | Expected Scalar Ir |
| --- | ---: | ---: |
| `inv_ntt` | `51.125%` | `165010561589105222461684581195` |
| `fwd_ntt` | `31.624%` | `102069194287243535497523814765` |
| `fwd_leaf` | `13.990%` | `45153119301605486347225276565` |
| `crt10_tab5` | `1.975%` | `6375801602297531269970605046` |
| `shard_route` | `0.216%` | `697947629628178117060915082` |
| `bpc_route` | `0.590%` | `1905826307085842680689408283` |
| `chain_hash` | `0.267%` | `860828158945639001887624053` |
| `preproc` | `0.188%` | `607771815324079345587109118` |
| `prologues` | `0.024%` | `78543709979103594892428807` |
| `aux_stream` | `0.000%` | `20971520000` |

| Sensitivity Variant | Claim | Delta (mbit) | `p_run_lb` | Peak Node RAM |
| --- | ---: | ---: | ---: | ---: |
| `primary_v94_fold_eta0995_hsc` | `87.060591` | `+0.000` | `0.999322743` | `15.9103 EiB` |
| `v81_v65_dag_p32_hsc0985` | `87.073544` | `+12.953` | `0.999468322` | `12.1921 EiB` |
| `v81_l24_p32_lowram_hsc0985` | `87.061648` | `+1.057` | `0.999552143` | `9.0712 EiB` |
| `v81_10p5x_b164_above_bday` | `87.136079` | `+75.488` | `0.999895627` | `9.1022 EiB` |
| `v81_6x_b172_above_bday` | `87.135253` | `+74.662` | `0.999863198` | `8.9667 EiB` |
| `v81_track_b_lt256tib_p48` | `87.199975` | `+139.384` | `0.999322610` | `0.0001 EiB` |
| `v81_no_ls64_armv80_0ls64` | `87.346961` | `+286.370` | `0.999322743` | `15.9103 EiB` |
| `v81_eta090_conservative` | `87.109458` | `+48.867` | `0.999322743` | `15.9103 EiB` |
| `v81_eta095_conservative` | `87.083060` | `+22.469` | `0.999322743` | `15.9103 EiB` |
| `v81_eta097_calibrated` | `87.072931` | `+12.340` | `0.999322743` | `15.9103 EiB` |
| `v81_eta098_calibrated` | `87.067953` | `+7.362` | `0.999322743` | `15.9103 EiB` |
| `v81_eta0985_calibrated` | `87.065485` | `+4.894` | `0.999322743` | `15.9103 EiB` |
| `v81_eta099_calibrated` | `87.063031` | `+2.440` | `0.999322743` | `15.9103 EiB` |
| `v81_eta0994_calibrated` | `87.061078` | `+0.487` | `0.999322743` | `15.9103 EiB` |
| `v81_eta0995_primary` | `87.060591` | `+0.000` | `0.999322743` | `15.9103 EiB` |
| `v81_eta0996_unrecommended` | `87.060105` | `-0.486` | `0.999322743` | `15.9103 EiB` |
| `v81_eta100_ideal` | `87.058164` | `-2.427` | `0.999322743` | `15.9103 EiB` |
| `v81_zero_hsc_uncond` | `88.659321` | `+1598.730` | `0.999322743` | `15.9103 EiB` |

| Ablation | Claim | Delta (mbit) |
| --- | ---: | ---: |
| `abl_base_v80_wsd_ref` | `87.085635` | `+25.044` |
| `abl_no_l24_dag_p32` | `87.073544` | `+12.953` |
| `abl_no_p31_b156_g32` | `87.061648` | `+1.057` |
| `abl_no_gd32_d64_fallback` | `87.060375` | `-0.216` |
| `abl_no_pure_r8_m32_ct_tr8_fallback` | `87.064588` | `+3.997` |
| `abl_no_v89_red7x50_t49_mul_sqr` | `87.062035` | `+1.444` |
| `abl_no_v89_zerohalfp_l5_48b_cmq10` | `87.062871` | `+2.280` |
| `abl_no_untw_m1` | `87.060591` | `+0.000` |
| `abl_no_zero_f2_pure_r8_io` | `87.061900` | `+1.309` |
| `abl_no_v93_allct_ip2b_gs_fallback` | `87.064298` | `+3.707` |
| `abl_no_v94_nolsl_fold_fallback` | `87.061760` | `+1.169` |
| `abl_no_fast_tbld_v77` | `87.060945` | `+0.354` |

## 7. Assembly Manifest (`19` `.s` Files, Dual-Target `clang -Werror` & `ld.lld -r` PASS)

| File | Bytes | Arch | SHA-256 (prefix) |
| --- | ---: | --- | --- |
| `aux_v91_tracka_ls64.s` | `28944` | `armv8.7-a+ls64` | `7d1575ef82659ea9...` |
| `cmq10_v69_leaf_ls64.s` | `45341` | `armv8.7-a+ls64` | `aae7cfe5e1aa1fdc...` |
| `crt10_tab5_v91_ls64.s` | `25813` | `armv8.7-a+ls64` | `4101a713dd73a3de...` |
| `crt10_tab5_v91_v80.s` | `14674` | `armv8-a` | `b10641599240ca59...` |
| `dft12_v76_18x_1mul_ls64.s` | `31193` | `armv8.7-a+ls64` | `84aece9bf62ec4ba...` |
| `dft6_fold36_v76_ls64.s` | `23905` | `armv8.7-a+ls64` | `67816cef5eb3c33f...` |
| `fp381_v69_red_kum_ls64.s` | `57045` | `armv8.7-a+ls64` | `1732f989a0bb3db3...` |
| `fp381_v76_eval5_leaf_ls64.s` | `50065` | `armv8.7-a+ls64` | `f6cf0ac04443af26...` |
| `fp381_w11_leaf_v80.s` | `58847` | `armv8-a` | `1764bd57a654cd4f...` |
| `inv12_v76_1mul_tw_crt10_ls64.s` | `39164` | `armv8.7-a+ls64` | `e4423182d9501c50...` |
| `ntt_v65_16x_tr8_u4_ls64.s` | `63484` | `armv8.7-a+ls64` | `13534352f8630f81...` |
| `ntt_v65_16x_v80.s` | `33614` | `armv8-a` | `8c592f14aa7b2780...` |
| `ntt_v81_18x_loc_idft6_ls64.s` | `38889` | `armv8.7-a+ls64` | `ca2aa0905e324081...` |
| `ntt_w13_madd_v80.s` | `15719` | `armv8-a` | `c818f80a907c9a93...` |
| `r8_v65_16x_ct_bar_u4_ls64.s` | `49357` | `armv8.7-a+ls64` | `c81e8d587503bcbe...` |
| `r8_v65_16x_ct_nobar_u4_ls64.s` | `47831` | `armv8.7-a+ls64` | `2afff8c25286d0f5...` |
| `r8_v65_16x_gs_u4_ls64.s` | `49269` | `armv8.7-a+ls64` | `19ef30bdfec0dc98...` |
| `r8_v65_16x_untw_u2_ls64.s` | `31902` | `armv8.7-a+ls64` | `5880d8aa9b9813f5...` |
| `r8_v69_16x_ct_nobar_m_u4_ls64.s` | `47835` | `armv8.7-a+ls64` | `4bd6913602dc4e3b...` |

## 8. Reproducible Verification

```bash
echo '{"quick": true, "mode": "default"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
echo '{"quick": false, "mode": "verify"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
```
