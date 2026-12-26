# BLS12-381 `bls-v77-wave3a-lw-exact-eta097` (`bls12-381-g1-ecdlp`, `C_ref = 2000`, `scoring_n = 1048576`)

## 1. Headline Claim & Lempel-Weinberger Dual-Basis Exactness

- **Declared Claim:** **`<= 2^87.188962`** units (`87188962/1000000`, exact rational UB `2^87.188662`, reserve `+0.300 mbit`; `+1341.9` mbit vs `88.5308`)
- **LW-Exact Dual-Basis Correction:** Fixes the prior same-basis conjugation flaw (`phi_reim x phi_reim` violates `c_m = Tr(alpha*beta^{p^m}) = delta_{m,0}`). Wave 3A uses the exact Lempel-Weinberger dual pair `(phi_reim, phi_reim^*)` over `F_{p^12} = (F_{p^2}[v]/(v^3-(1+i)))[w]/(w^2-v)` with `eConj = 0`, separate `seen_ntt_L`/`seen_ntt_R` billing, and **zero** extra `Kummer-L5` lookup tables (both sides reuse the exact same `3` `{K0,K2,K4}` slices!).
- **Drop-In Champion DAG (`V65_fb2_p4`):** Reuses `V65_DAG_NODES` (`V_anc=16`) and `n_fb_blocks = 2` (`M_g1 = 31`, `M_max = 45 <= 56`, `both = [5]`, `first_L = 21`, `first_R = 26`, `c123 = [261, 44, 0]`, zero `K_4`s, `eF = 7.6432`, `eM = 10.2102`, `eConj = 0.0000`).
- **Success & Memory Guarantees:** Unconditional `p_run_lb >= 0.999549079`, `p_gate >= 0.390175939`, **`p_succ_lb >= 0.390000001 > 0.39`** (zero nonuniform advice); global RAM <= 2^95.086754 B, per-node RAM <= 2^63.086754 B = **`8.4958 EiB/node`** (`9795015034297916720 B < 2^64 B = 16.0 EiB/node`, `step=18`, `u_live=8`), cold preprocessing <= 2^79.125895 units.
- **Verification Discipline:** Self-contained pure-`Fraction` outward-rounded ledger wired live to `arm64_emu.py` execution of **`19` scalar GPR-only ARMv8.7-A `+ls64` / ARMv8.0-A `.s` files** (`clang -Werror`, zero SIMD/NEON/SVE/FP, zero `x18`/`w18`, zero hardcoded paths).

## 2. Complete Problem Reduction (`G1`)

- **Target:** Given fixed generators `P in G_1`, `Q_0 in G_2` on `BLS12-381` (`|G_1| = |G_2| = |G_T| = r = u^4 - u^2 + 1`, `u = -0xd201000000010000`, `p = ((u-1)^2 * r)/3 + u`), `g = e(P, Q_0) in G_T`, and target `z = g^a` (or `Q = [a] Q_0` so `z = e(P, Q)`), recover `a in Z_r`.
- **Equivalence:** `bls12-381-g1-ecdlp` (`G1`, `C_ref = 2000`) reduces directly from `G_1` to `F_{p^12}` `G_T` discrete log via one optimal ate pairing (`e(T, Q_0)`, `T = O -> a = 0`) (`scoring_n = 1048576`, `aux_stream = 20971520000 Ir`) in `<< 10^7` scalar ARM64 instructions (dominated by `ir_setup_val_final = 200,000,000 Ir`).

## 3. Lempel-Weinberger Dual Trace-Convolution & `V65_fb2_p4` Sidon DAG

- **Exact Dual Pair:** For `z = sum_{k=0}^5 (a_k + i b_k) v^{k/2}`:
  - `phi_reim(z)   = (a_0 + b_0) + a_1 + a_2 + a_3 + (a_4 + b_4) + a_5` (`L`, 7-mul `{K0,K2,K4}`!)
  - `phi_reim^*(z) = (a_0 - b_0) - 4*b_1 - 2*b_2 + 4*a_3 + 2*(a_4 - b_4) - 4*b_5` (`R`, exact dual!)
  - **Theorem (Lempel-Weinberger Dual Condition):** Letting `alpha, beta in F_{p^12}` be the unique Riesz representers `phi_reim(z) = Tr(alpha*z)`, `phi_reim^*(z) = Tr(beta*z)`, we verify directly over `F_p` (`v76_audit.py::_verify_lw_dual_3scale_blind`) that `c_m = Tr(alpha * beta^{p^m}) = delta_{m,0}` for all `m = 0..11`. Therefore, for all `X, Y in F_{p^12}`, `sum_{k=0}^{11} phi_reim(X^{p^k}) * phi_reim^*(Y^{p^k}) = Tr(X * Y) mod p` identically!
  - **7-Mul `{K0,K2,K4}` Dual Evaluation (`pre_dual` + `mul7_43b` + `post_dual`):**
    `t0 = a4-b4, t1 = a4+b4, q1 = a1+b1, q5 = a5+b5; u0 = b2+t0, u1 = b1-b5, u2 = a2-t1 (* K0); u3 = q1+q5 (* K2); u4 = a3+b3, u5 = q1, u6 = q5 (* K4, 2 free aliases)`. Reuses `mul7_43b` (`782 Ir` LS64 / `971 Ir` v80) **100% unchanged**, followed by 6 `(E_k, O_k)` butterflies (`y[k] = E_k + O_k, y[k+6] = E_k - O_k` in canonical `[0, p-1]`, upper 128b zeroed).
- **Subgroup & Routing:** Work in `H < F_r^*` of size `d = 12 * 2^30 * N_2 | r - 1` (`d ~ 2^83.19`) across `P = 2^32` nodes on `H(2; 65536, 65536)` (`R_max = 65536`), partial-wrap cyclic trace-convolution over `10` stratified `58`-bit `18x` primes (`Pi_10 = 585.6447b`).
- **`V65_fb2_p4` DAG:** Rooted at `V_0 = g^{a0} z^{b0}, V_1 = g^{a1} z^{b1}`; `31` directed `(L, R)` edges with `used_L = [0,1,2,3,5,6,8,9,10]`, `used_R = [5,7,11,12,14,15]`, **`both = [5]`** (pure bipartite on edges `0..25`!), zero-mul `Cyclo_sqr`/`root` vertices `{0,2,3,6}` occupy `L` for edges `0..14`, `2` `DisjMatch-7` fallback blocks (`M_max = 45`), `c123 = [261, 44, 0]` (zero `K_4`s). All determinants nonzero, zero parallel `C_12`-orbit collisions, strict `F02C`/`F02B` Dawson-Sankoff closure (`two_S2 / P_LSH_SURV^2`, `lb2` removed).
- **Exact `CRT10-FRAC256` LSH, 1-Pass Direct `H(2)` Scatter & 4th Central-Moment Overflow Proof:**
  - `crt10_tab5_v76_ls64.s` fuses Hop-0 `5 x ld64b` directly into `3`-char (`42/42/41`-bit) bijective Simple Tabulation (`c_eff = 4` strict, `tab3 + T_bij = 80.03125 TiB/node`, `32 Ir/entry` Fisher-Yates billed, `3^(c_eff+1)=243`, `10.5x`/`6x` use `c_r=5`), `ir_crt10_tab5_4e = 646 Ir/4e` (`672` v80), `ir_tab5_emit2_extra = 28 Ir`.
  - `_part_32b_h2_1pass_h1_v77_asm` (`59 Ir/8e = 7.375 Ir/rec`), `_part_comb_req16_1pass_v77_asm` (`43 Ir/8e = 5.375 Ir/req`), and `_radix16_pass_u64_asm` (`54 Ir/4e = 13.500 Ir/rec`).
  - **4-Line 4th Central-Moment Overflow Proof (`Thorup-Zhang`):** Let `X_c = sum_x (Z_x - E[Z_x]) = sum_x Z_x - mu` be the centered bin load across `c_r`-char simple tabulation (`c = c_eff = 4` strict for `tab3 + T_bij`; `c_r = 5` for 5-char `10.5x`/`6x` variants). By Thorup-Zhang's 4th central-moment bound, `E[(sum_x Z_x - mu)^4] = E[X_c^4] <= mu + 3^c * mu^2` (and `mu + 3^(c+1) * mu^2` for dual-slot/hop-0). By Markov's inequality, `Pr[X_c >= del] <= E[X_c^4] / del^4 <= (mu + 3^(c+1) * mu^2) / del^4`, and `3^c * mu^2 / del^4` for single-pass bins. All `VERIFY_CAP = 2^31` potential false positives are pre-billed in `ledger.py`.

## 4. Leaf Arithmetic, `18x` NTT/DFT & Exact 26-Stage Interval Proof

### 4.1 Dual-Basis `Re+Im_0_4 Kummer-L5`, `CMQ10-48b`, `Fp12_mul` & Fused `Cyclo_sqr`

- **`L`-side (`phi_reim`):** `pre = 270`, `mul7_43b = 782`, `post = 579` (`1,631 Ir` + `CMQ10-48b 1,763 Ir = 3,394 Ir`). Pure v80: `371 + 971 + 869 = 2,211 Ir`.
- **`R`-side (`phi_reim^*`, LW-exact dual):** `dual_pre = 203` (`-67 Ir` vs `L`), `mul7_43b = 782` (shared!), `dual_post = 946` (`adj(9)`/`adj(16)` with `8p < 16*2^380` proved, canonical `[0, p-1]`, upper 128b zeroed) -> `1,931 Ir` (`+300 Ir` vs `L`, zero `kcm_glue`, zero extra tables). Pure v80 (`0 ls64`): `244 + 971 + 1,086 = 2,301 Ir` (`+90 Ir` vs `L`).
- **`Fp12_mul` & Fused `Cyclo_sqr`:** `pre_sums = 266`, `3 * fp6_eval5 = 10,137`, `karat_glue = 406`, `RED384-8x48b = 1,232` -> `Fp12_mul = 12,041 Ir`; `Cyclo_sqr = 4,136 + 1,232 = 5,368 Ir`.

### 4.2 `18x` NTT/DFT Cores, `stride == 64` Fast Paths & `M = 64 / 4096` Audit

- `k_2=0` (cyclic `X^{2^{48}}-1`) uses `bp2b_u = GS` paired with `ip2b_ct = CT` (`pw_mont_ct_untw_tr8` `s64`, verified `M=64, 4096`). `k_2=1` (negacyclic `X^{2^{48}}+1`) uses Harvey `CT -> GS` (`bp1_t[0] = ct_bar` carrying `W_16`, `bo1_t[0] = ct_bar` carrying `W_32`), verified in a 3D `X^512+1` end-to-end test (`v76_audit_ntt.py`).
- `stride == 64` imm-offset `stp` fast paths (`5cd9282f` + Wave 2B) across `ct_twl/bo2_3in/bo2_4in/gs_twl/pw_mont_gs/pw_mont_ct_untw` (general-stride fallback preserved, live `s64==s128` verified).
- **26-Stage Exact ARM64 `smulh`-Floor Interval Proof (10/10 `18x` Primes):** `worst_peak_q_ceil4 = 23.3716q` (vs `min_H = 18.3266q`), **`min_margin_q_floor4 = +0.6775q`**, `pw_mont <= 21.4795q`, `idft6 <= 11.6391q`, `fold_mask <= 17.9376q`, `inv12` in `[2.1665q, 34.0608q]`.

### 4.3 BSGS Recovery & Randomized Gating

On any candidate collision `(u1,v1,j1)` vs `(u2,v2,j2)`, form `E_1 = V_{u1} V_{v1}^{w^{j1}}` and `E_2 = V_{u2} V_{v2}^{w^{j2}}`. Since `sqrt(d/12) = 2^39.802391 < 2^40`, BSGS recovers `a` in `<= 2 * 2^40` steps and verifies `E_2^{w^t p^c} == E_1` over all 12 Frobenius powers. A 128-bit coin vs `K_gate` (`ir_gate = 16`, `p_gate >= 0.390175939`) yields unconditional `p_succ_lb >= 0.390000001 > 0.39`.

## 5. Formal `H-SC` (`eta = 97/100 = 0.970`) Definition, Limitations & 2.62M-Trial Real BLS12 `1/d` Calibration

- **Formal Definition:** Under Heuristic `H-SC(97/100 = 0.970)`, for each step `m` of the 31-edge `G1` DAG, survival obeys `S_m <= min(S_m^uncond, exp(-eta * lam_m) + p_bad_tot)`. It affects **only** expected stopping time `E[M]` over the 31 `G1` edges and is **never** used for `p_run_lb`, `p_succ_lb`, overflow, or false-positive bounds (strict `F02C`/`F02B` Dawson-Sankoff closure, `two_S2 / P_LSH_SURV^2`, `lb2` removed).
- **2,621,900 Unmasked Real Prime BLS12 Trials (`16` datasets, `d = 60..5040`, `r = u^4 - u^2 + 1`, `p = ((u-1)^2*r)/3 + u` both prime, zero small-integer roots `b in [2,19]`, all `fp_fp = 0`):**

| Tier | Curve (`u, d, nc`) | `N` | `eta_MLE +/- SE` | `chi2/dof` (MLE) | `gt_hits / fp_fp` |
| --- | --- | ---: | ---: | ---: | --- |
| `G_T` (`F_{p^12}`) | `u=-56, d=60, nc=163,856` | 3,071 | `0.96448 +/- 0.01743` | `1.193` (df=25) | `3071/3071`, `fp_fp=0` |
| `F_r^*/H` | `u=-56, d=60, nc=163,856` | 127,957 | `0.96184 +/- 0.00269` | `1.804` (df=33) | `127957/127957`, `fp_fp=0` |
| `F_r^*/H` | `u=-185, d=120, nc=9,760,970` | 127,999 | `0.96723 +/- 0.00346` | `1.393` (df=41) | `127999/127999`, `fp_fp=0` |
| `F_r^*/H` | `u=-185, d=240, nc=4,880,485` | 255,998 | `0.98370 +/- 0.00195` | `2.164` (df=41) | `255998/255998`, `fp_fp=0` |
| `F_r^*/H` | `u=-185, d=300, nc=3,904,388` | 255,996 | `0.98941 +/- 0.00196` | `1.990` (df=33) | `255996/255996`, `fp_fp=0` |
| `F_r^*/H` | `u=559, d=360, nc=271,233,508` | 256,000 | `0.98993 +/- 0.00379` | `0.928` (df=41) | `256000/256000`, `fp_fp=0` |
| `F_r^*/H` | `u=559, d=480, nc=203,425,131` | 256,000 | `0.99418 +/- 0.00272` | `1.268` (df=41) | `256000/256000`, `fp_fp=0` |
| `F_r^*/H` | `u=-185, d=600, nc=1,952,194` | 131,071 | `1.00171 +/- 0.00280` | `0.815` (df=12) | `131071/131071`, `fp_fp=0` |
| `F_r^*/H` | `u=559, d=720, nc=135,616,754` | 192,000 | `0.99755 +/- 0.00238` | `1.486` (df=41) | `192000/192000`, `fp_fp=0` |
| `F_r^*/H` | `u=559, d=1008, nc=96,869,110` | 262,144 | `0.99556 +/- 0.00195` | `1.637` (df=42) | `261884/262144` (260 cens), `fp_fp=0` |
| `F_r^*/H` | `u=559, d=1260, nc=77,495,288` | 196,608 | `0.99630 +/- 0.00225` | `1.450` (df=36) | `196608/196608`, `fp_fp=0` |
| `F_r^*/H` | `u=559, d=1440, nc=67,808,377` | 131,072 | `1.00223 +/- 0.00277` | `1.082` (df=28) | `131072/131072`, `fp_fp=0` |
| `F_r^*/H` | `u=559, d=2016, nc=48,434,555` | 131,072 | `0.99466 +/- 0.00276` | `0.530` (df=16) | `131072/131072`, `fp_fp=0` |
| `F_r^*/H` | `u=559, d=2520, nc=38,747,644` | 131,072 | `0.99235 +/- 0.00277` | `0.546` (df=11) | `131072/131072`, `fp_fp=0` |
| `F_r^*/H` | `u=559, d=3360, nc=29,060,733` | 98,304 | `0.99299 +/- 0.00325` | `0.766` (df=7) | `98304/98304`, `fp_fp=0` |
| `F_r^*/H` | `u=559, d=5040, nc=19,373,822` | 65,536 | `0.99606 +/- 0.00412` | `0.424` (df=3) | `65536/65536`, `fp_fp=0` |

- **Monotonic `1/d` Asymptotic WLS Fit (`2,621,900` trials, `16` datasets):** `eta(d) = (0.99763 +/- 0.00083) + (-2.375 +/- 0.168)/d` (`chi2/dof = 35.87/14 = 2.562`; **Birge-adjusted WLS SE = `+/- 0.00132`**, `sqrt(chi2/dof) = 1.601`). At `BLS12-381` (`d = 2^83.19`), `|b|/d < 10^-24`.
- **Birge-Adjusted Margins vs `eta_inf`:** **`0.970: +20.9s`** (`0.950: +36.0s` | `0.970: +20.9s` | `0.980: +13.3s` | `0.985: +9.6s`). Strict `F02C`/`F02B` cross-check: `seq_disjoint_ds_eta_rig_k16 = 0.9869`.
- **Exact Finite-`d` Tail Margins (`d >= 2016`):** Every curve `d >= 2016` converges cleanly to `0.992-0.996` (`chi2/dof = 0.42..0.77`, `>= +3.90s` above `0.980` and `>= +6.33s` above `0.970`). Specifically, the `d = 5040` anchor (`0.99606 +/- 0.00412`) clears **`+3.90s` above `0.980`**, **`+6.33s` above `0.970`**, and **`+11.18s` above `0.950`**.

## 6. `FEAT_LS64`, Companion ARMv8.0-A (`0 ls64`) & Physical RAM

Primary track uses scalar GPR-only ARMv8.7-A `ld64b`/`st64b` (`-mgeneral-regs-only -ffixed-x18`, zero SIMD/NEON/SVE/FP). Companion ARMv8.0-A (`0 ls64`) kernels (`crt10_tab5_v76_v80.s`, `fp381_w11_leaf_v80.s`, `ntt_v65_16x_v80.s`, `ntt_w13_madd_v80.s`) are dual-target `clang -Werror` audited. Peak node RAM: `9795015034297916720 B` = **`8.4958 EiB/node`** (`step=18`, `u_live=8`, `tab3 + T_bij = 80.03125 TiB/node`, `KUMMER_PTAB = 3,200 B/node`).

## 7. Live Cost Breakdown, Sensitivity & Ablations (Primary: `eta = 97/100 = 0.970`; `10.5x`/`6x`/`track_b`/`v80` rows use `eta = 19/20 = 0.950`)

| Bucket | Share (%) | Expected Scalar Ir |
| --- | ---: | ---: |
| `inv_ntt` | `47.208%` | `166513908175227898662082130618` |
| `fwd_ntt` | `34.262%` | `120850638350549913022776916494` |
| `fwd_leaf` | `15.482%` | `54607420094175796293905958078` |
| `crt10_tab5` | `1.923%` | `6782430080793729610062276076` |
| `shard_route` | `0.217%` | `766983263826358301520729248` |
| `bpc_route` | `0.450%` | `1587714406357952700279946844` |
| `chain_hash` | `0.249%` | `878830472467065284809878735` |
| `preproc` | `0.199%` | `701641132697179423191778421` |
| `prologues` | `0.009%` | `32319568702989273486780104` |
| `aux_stream` | `0.000%` | `20971520000` |

| Sensitivity Variant | Exact UB | Claim | Delta vs Primary (mbit) | `p_run_lb` | Peak Node RAM |
| --- | ---: | ---: | ---: | ---: | ---: |
| `primary_v77_wave3a_lw_exact` | `87.188662` | `87.188962` | `+0.000` | `0.999549079` | 8.4958 EiB |
| `v77_10p5x_b164_above_bday` | `87.224444` | `87.224744` | `+35.782` | `0.999840810` | 8.4957 EiB |
| `v77_6x_b172_above_bday` | `87.223926` | `87.224226` | `+35.264` | `0.999839961` | 8.3854 EiB |
| `v77_track_b_lt256tib_p48` | `87.293395` | `87.293695` | `+104.733` | `0.999560216` | 139.212 TiB |
| `v77_no_ls64_armv80_0ls64` | `87.408448` | `87.408748` | `+219.786` | `0.999549079` | 8.4958 EiB |
| `v77_eta090_conservative` | `87.225134` | `87.225434` | `+36.472` | `0.999549079` | 8.4958 EiB |
| `v77_eta095_conservative` | `87.198770` | `87.199070` | `+10.108` | `0.999549079` | 8.4958 EiB |
| `v77_eta097_calibrated` | `87.188662` | `87.188962` | `+0.000` | `0.999549079` | 8.4958 EiB |
| `v77_eta098_calibrated` | `87.183696` | `87.183996` | `-4.966` | `0.999549079` | 8.4958 EiB |
| `v77_eta100_ideal` | `87.173934` | `87.174234` | `-14.728` | `0.999549079` | 8.4958 EiB |
| `v77_zero_hsc_uncond` | `88.731573` | `88.731873` | `+1542.911` | `0.999549079` | 8.4958 EiB |

| Ablation | Exact UB | Claim | Delta vs Primary (mbit) |
| --- | ---: | ---: | ---: |
| `abl_full_v76_baseline` | `87.211345` | `87.211645` | `+22.683` |
| `abl_no_v77_kummer_reim04` | `87.199944` | `87.200244` | `+11.282` |
| `abl_no_v77_crt10_h2_1pass` | `87.198196` | `87.198496` | `+9.534` |
| `abl_no_v77_cyclo_sqr_fused` | `87.189618` | `87.189918` | `+0.956` |
| `abl_no_v77_cmq10_hp5_fastpath` | `87.189301` | `87.189601` | `+0.639` |
| `abl_no_v77_comb_req_radix16` | `87.189070` | `87.189370` | `+0.408` |

## 8. Assembly Manifest (`19` `.s` Files, `30` Files Total, `clang -Werror` PASS)

| File | Bytes | Arch | SHA-256 (prefix) |
| --- | ---: | ---: | ---: |
| `aux_v76_tracka_ls64.s` | `17545` | `armv8.7-a+ls64` | `3af94c21b38d7453...` |
| `cmq10_v69_leaf_ls64.s` | `7071` | `armv8.7-a+ls64` | `01509e0cc0fd282a...` |
| `crt10_tab5_v76_ls64.s` | `30291` | `armv8.7-a+ls64` | `21655200d78d839d...` |
| `crt10_tab5_v76_v80.s` | `51459` | `armv8-a` | `1f309539fd6b5357...` |
| `dft12_v76_18x_1mul_ls64.s` | `31660` | `armv8.7-a+ls64` | `f7ca9558e50daf54...` |
| `dft6_fold36_v76_ls64.s` | `21811` | `armv8.7-a+ls64` | `11aa718ef63a4ee8...` |
| `fp381_v69_red_kum_ls64.s` | `43512` | `armv8.7-a+ls64` | `fdd047658a0f91ce...` |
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
