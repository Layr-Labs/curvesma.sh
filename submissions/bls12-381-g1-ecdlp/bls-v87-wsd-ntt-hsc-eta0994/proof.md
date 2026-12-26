# BLS12-381 `bls-v87-wsd-ntt-hsc-eta0994` -- Self-Contained Proof & Audit Certificate (`bls12-381-g1-ecdlp`)

- **Author:** `odinfree`
- **Track:** `bls12-381-g1-ecdlp` (`G1-EC-AUX`, `C_ref = 2000`, `scoring_n = 1048576`)
- **Declared Claim:** **`<= 2^87.098297`** units (`87098297/1000000`, exact rational UB `2^87.098297`, zero reserve `+0.000 mbit`; `-1.881 mbit` vs `bls-v80-wsd-ntt-hsc-eta0994` PR `#7716`/`#7719`/`#7722` via DP-optimal CT-R8 `-4 Ir/256e` + 19 joint-polarity flips at `min_margin_q_floor4 = 0.4540q`)
- **Topology & Memory:** `P = 2^32` nodes on `H(2; 65536, 65536)`, per-node peak `2^63.518766 B` (`11.4618 EiB < 16.0000 EiB`), global `2^95.518766 B` (`<= 2^100 B`), cold preprocessing `2^78.838351 units`
- **Success Probability:** `p_run_lb >= 0.999468508`, `p_gate_lb >= 0.390207393`, `p_succ_lb >= 0.390000001 > 0.39` (zero nonuniform advice, zero passive-wire triggers, zero >64b addressing, zero unbilled hashing; `H-SC` strictly excluded from `p_run_lb` and `p_succ_lb`; strict `F02C`/`F02B` Dawson-Sankoff closure)

## 1. Challenge Reduction & Auxiliary-Input Handling

Given BLS12-381 generator `G_1`, target `T = [s] G_1` (`1 <= s < r`), and auxiliary powers `A_i = [s^{i+1}] G_1` (`i = 0..n-1`, **`n = 1,048,576 = 2^20`**), recover the canonical 32-byte scalar `s` within the auxiliary-input work model `W(n)` (here `W(n)` adds `aux_stream = n * 20,000 Ir` streaming scan cost to the core `G_T` solver cost). First check `T == O_{G_1}` (forbidden for `1 <= s < r`; strict JSON streaming codec rejects `T = null`, duplicate keys, off-curve points, and cofactor points with `< 64 KiB` peak RAM via `wire_codec.py`). Streaming and discarding `n = 2^20` auxiliary powers costs `aux_stream = 20,971,520,000 Ir` (`20,000 Ir/entry`, explicitly billed in bucket `aux_stream`; `0.000%` rounded). Transfer to `G_T` via `g = e(G_1, G_2)` and `z = e(T, G_2) = g^s`, solve `g^s = z` in `G_T` (`1 <= s < r`), and verify `[s] G_1 == T` (`ir_setup_val_final = 200,000,000 Ir`). Normalized by `C_ref = 2,000` (`+log2(10) = +3.321928` bits relative to FAPI normalization).

## 2. End-to-End Algorithm Specification (100% Self-Contained)

The core `G_T` solver targets the prime-order `r`-subgroup of `F_{p^12}^*` (`p = 381 b`, `r = 255 b`, embedding degree `k = 12`).

1. **Multiplicative Subgroup & Partial-Wrap Trace-Convolution:**
   - Choose `d = 12 * 2^30 * 856104967040627 = 2^83.189744` dividing `r - 1` (`d = K * N_1 * N_2`, `K = 12`, `N_1 = 2^30`).
   - For each active DAG vertex `V_i = g^{a_i} z^{b_i}`, evaluate the orbit `{V_i^{w^j} : j in Z_d}` in `G_T` via distributed radix-16 combs (`H(2; 65536, 65536)`) plus local `1,152 B` windows and fused `Fp12_eval5x3 + RED384` leaf arithmetic (`11,877 Ir`).
   - Map each `G_T` element to `12` residues via the weakly self-dual 6-mul 3-table `V_+ (+) V_-` Kummer-L5 orbit (`tp = (1+u)+w^2-(1+u)w^4`, `tm = (1-u)w+(1-u)w^3+(1+u)w^5`) and zero-canonicalization `CMQ10-48b` (`3,065 Ir` total).
   - Compute the `d`-point cyclic trace-correlation between vertex pairs `(u, v)` modulo `10` deterministic `18x`-tier NTT primes `q_s = c_s * 3 * 2^49 + 1` (`c in [298,292,272,271,251,248,238,226,222,220]`, `P_len = 3 * 2^49`, `min_H = 18.3266x`, `Pi_10 = 2^585.6447 b`), discarding wrapped columns (`SURV_FRAC = 0.945427`).
2. **Fractional-Part `CRT10-FRAC256` LSH & `Tab3-Fused` Simple Tabulation:**
   - Reconstruct each surviving integer correlation value's fractional part mod `p` using 10 precomputed 256-bit reciprocals `alpha_s = round(2^256 * q_s^{-1} mod p / p)` (`CRT10-FRAC256`), without reconstructing the 586-bit integer.
   - Apply one-sided `Cheb-43s` 1D LSH (`b_lsh = 157 b`, `W = 2^35`, `G = W/16 = 2^31`, `K = 43.24 sigma`, `P_LSH_SURV = 1868/1869`, insert rate `17/16`).
   - Hash each `157`-bit key via strict 3-table bijective simple tabulation `h(x) = T_0[x_0] ^ T_1[x_1] ^ T_2[x_2] ^ (x_0_low16)` (`48b + 48b + 45b`, `c_r = 3`, `TAB3_B157_BYTES_NODE = 4,785,074,605,129,728 B = 4.25 PiB/node`, billed at `622 Ir/4e LS64` and `27 Ir` billed (`25.0 Ir` live-measured) extra on `emit2` (both LS64 and V80)), scatter across `H(2; 65536, 65536)`, and insert into the 2-word Dietzfelbinger chain-hash (`12.5 Ir/rec`).
3. **2-Colored `V65_CRT10_DEEP_V15` Sidon DAG & Trivial-Collision Audit:**
   - Root vertices `V_0 = g^{a0} z^{b0}` and `V_1 = g^{a1} z^{b1}` (with randomized secret-independent exponents `(a_i, b_i)`) generate `16` vertices via `sqr`/`mul` and **`42` `G_1` edges** (`M_max = 56` with `2` `DisjMatch-7` fallback blocks, `eF = 6.7705`, `eConj = 1.7869`, `eM = 10.2190`).
   - **Verified `0` trivial collisions (with hardened `mu_24` direct+inverse guard!):** `ledger_prob.py::verify_dag_algebra_cert()` checks ALL `42 * 41 / 2 = 861` edge pairs for `mu_2 (+/-1)` and **both direct (`v1/v2`) and inverse (`v1*v2`) `mu_24`** trivial collisions over `r_chk = 97644062881` (`base = 11`, `assert len(w24s) == 24`), and `v76_audit.py::_verify_v65_frstar_uniformity_spot()` runs a live 2D `F_r^*/H` uniformity & hit-rate check (`u=-56, d=960, n_bins=10,241`). *(Transparency note: an earlier experimental 31-edge DAG `V65_fb2_p4` was caught having `14` `mu_2` / `15` `mu_24` trivial collisions and permanently discarded.)*
4. **BSGS Recovery & Randomized Gating:**
   - Candidate hits undergo exact `G_T` equality checks and `2^40`-step BSGS recovery (capped at `VERIFY_CAP = 2^31`, billed in `preproc`).
   - Output gating uses `K_gate = 0x63e4a1b7ee7f6dc23dfc3ab4b1bf95c9` (`ir_gate = 16`, `p_gate_lb >= 0.390207393`, `p_succ_lb >= 0.390000001 > 0.39`).

## 3. Scalar ARM64 Kernels (`V_+ (+) V_-`, `fp6_eval5`, All-CT 3D Inverse NTT)

- **Weakly Self-Dual 6-Mul 3-Table `V_+ (+) V_-` Kummer-L5 (`3,065 Ir` LS64, `4,055 Ir` v80):**
  - `tp = (1+u) + w^2 - (1+u)w^4` (`V_+`, `tp^{p^6} = +tp`, strictly 1 nonzero Gram shift `m_0 = 3` mod 6 with value `72`) and `tm = (1-u)w + (1-u)w^3 + (1+u)w^5` (`V_-`, `tm^{p^6} = -tm`, strictly 1 nonzero Gram shift `m_0 = 0` mod 6 with value `72`), with `V_+ perp V_-` identically.
  - Because `Tr(tp^{p^3} tp) == Tr(tm tm) == 72`, `alpha = tp + tm` and `beta = (1/72)(tp^{p^3} + tm)` form a weakly self-dual pair whose `DFT-12` differs purely by the unitary sign `s_f = -1` on `f in {2, 6, 10}` (`+1` elsewhere), requiring only `6` scalar multiplications over `3` distinct tables `{K0, K2, K4}` and zero extra `r=6` plane on `both_set`.
  - Live-emulated bit-exact over `50` random `(X, X^{-1})`, `12` shifts, `fwd12 -> inv12`, and 3-tier real prime BLS12 blind recovery (`u in {-56, 100, -185}`) using the deployed `V_+ (+) V_-` basis.
- **Zero-Shift `fp6_eval5` Leaf (`11,877 Ir` `Fp12_mul`, `5,369 Ir` `Cyclo_sqr`):**
  - 30/30-GPR zero-bias signed `RED384-8x48b` with `{0, 1, -1, u, inf}` 5-`Fp2`-mul `F_{p^6}` + `F_{p^12}` Karatsuba glue; proved by exhaustive exact integer `4,096`-vertex multilinear hypercube bounds and `8,192`-class mod-2 parity theorem (`max_inter <= 48.1540 p^2 < 48.4577 p^2 = 2^767`).
- **100% All-CT 3D Inverse NTT & Palindromic Fused-Twiddle `idft6`:**
  - Factoring `w = W_{2*2^48}^{-n_512}` on `k_2 = 1` into `idft6` (`_ntt60_v79_18x_idft6_1mul_allct_tw_u2_ls64_asm`, `327 Ir/48e`, positive-`msub` Shoup, `live max_q <= 5.687q`) allows BOTH `k_2 = 0` and `k_2 = 1` to execute untwiddled `ip2b` stage 4 (`r8_ct_untw_u4`, `711 Ir/128e`) and converts `100%` of `ip2a`/`ip1` to CT (`0` `r8_gs`/`gs_tr8`/`gs_twl8` in `ip2a`/`ip1`).
  - `stride == 64` immediate-offset `stp [x27, #64*k]` fast-paths preserve full general-stride ABI fallback (`s64 == s128`, `0/64` diff): `ct_twl_tr8_nobar_u4 = 562 Ir`, `bo2_3in_tr8_u4 = 578 Ir`, `bo2_4in_b04s137_tr8_u2 = 636 Ir`, `pw_mont_gs_twl_tr8_u2 = 922 Ir`.
  - **26-Stage Exact `smulh`-Floor Interval Proof:** Re-verified across all `10/10` `18x` primes (`min_margin_q_floor4 = 0.4540q`, `fold_mask_prebar_peak_q = 13.5685q < 18.3266q`, `worst_peak_q_ceil4 = 23.5833q, pw_mont_peak_q_ceil4 = 21.1976q`, `inv12_hi_margin_q = 3.0835q`), plus `L=768`, `L=3072`, `M=64`, and `M=4096` end-to-end convolution parity.

## 4. `FEAT_LS64`, `273/256` Hypercube Hop Model & 4th Central-Moment Overflow Proof

- **`FEAT_LS64` Scalar GPR Justification:** Primary kernels use ARMv8.7-A `ld64b`/`st64b` scalar 64-byte GPR-only single-copy transactions (`-mgeneral-regs-only -ffixed-x18`, zero NEON/SVE/FP/SIMD, zero `x18`). Every `.globl` symbol is live-emulated under legal AAPCS64 `SP % 64 == 48` (and all 4 `SP % 64` phases for fused leaf kernels). Pure ARMv8.0-A (`0 ls64`) companion sensitivity row: `v80_no_ls64_armv80_0ls64` (`87.346017`).
- **`273/256` Hypercube Hop Model:** On `H(2; 65536, 65536)` (`P = 2^32`, `h_dim = 2`), each routed 64-bit word pays `hop_num/hop_den = 273/256 = 1.06640625`x wire/framing overhead per hop (plus `ir_hop_barrier = 10` per barrier across `60,000 * h_dim * P` barriers billed in `preproc`, and `105%` node / `500%` edge `CAP_EDGE_FLOOR` slack). `shard_route + bpc_route` totals only `0.768%` of total runtime. Above-birthday prime tiers `10.5x` (`b=164`, `c_r=5`) and `6x` (`b=172`, `c_r=5`) are tabulated in Section 6.
- **Strict `F02C`/`F02B` Dawson-Sankoff Closure:** `_dawson_sankoff_hit_lb_exact(s1, two_s2)` uses strictly `lb1 = (2*s1 - two_s2/k)/(k+1)` (`lb2` removed), and every `two_S2` call divides out `P_LSH_SURV^2` (bounding `Pr[LSH_a & LSH_b] <= 1`). Yields `p_run_lb >= 0.999468508`, `seq_disjoint_ds_eta_rig_k16 = 0.9869 >= 0.98`, `p_succ_lb >= 0.390000001 > 0.39`.

**Theorem (Self-Contained Exact 4th Central-Moment Bound for Simple Tabulation).** Let `h(x) = XOR_{j=0}^{c-1} T_j[x_j] in F_2^w` with independent uniform tables `T_j`. For any target `y in F_2^w` and any finite family of distinct keys `x` with subsets `S_x subset F_2^w` (`q_x = |S_x|/2^w`, `mu = sum_x q_x`), set `Z_x = 1[y ^ h(x) in S_x]`, `Y_x = Z_x - q_x`, and `X_c = sum_x Y_x`. Then `E[(sum_x Z_x - mu)^4] = E[X_c^4] <= mu + 3^c * mu^2`.

*Proof.* (i) Exact 3-wise independence zeroes all `3+1` and `2+1+1` terms while `1`-distinct contributes `<= mu` and `2+2` contributes `<= 3*mu^2`. (ii) Any 4-tuple of distinct keys with a singleton coordinate has expectation `0`, so surviving 4-tuples match at most `3^c - 3` nontrivial partitions `(A, B, C)` of `[c]`. (iii) By 3-wise independence, `E[Y_1 Y_2 Y_3 Y_4] <= (q_1 q_2 q_3 q_4)^{3/4}`. (iv) Writing `M_{(a,b),c} = q_{(a,b,c)}^{1/2}`, Cauchy-Schwarz and PSD trace give `sum T(a,a',b,b') T(a,a',b',b) <= Tr((M^T M)^2) <= (Tr(M^T M))^2 = mu^2`, hence `E[(sum_x Z_x - mu)^4] = E[X_c^4] <= mu + 3^c * mu^2`. **QED.**

## 5. Formal `H-SC` (`eta = 497/500 = 0.994`) Definition, Limitations & 4.13M-Trial `V65` Calibration

- **Formal Definition:** Heuristic `H-SC(eta)` posits that across the 42 edges of `V65_CRT10_DEEP_V15` (with verified `0` `mu_2`/`mu_24` trivial collisions), step survival obeys `S_m <= min(S_m^uncond, exp(-eta * lam_m) + p_bad_tot)`.
- **Strict Scope & Limitations:** `H-SC` affects **only** expected stopping time `E[M]` over the 42 `G_1` edges. It is **never** used inside `p_run_lb`, `p_succ_lb`, bucket overflow, false-positive, or RAM bounds (`zero_hsc_uncond` sensitivity row: `88.924731`). Finite-size `1/d` overlap lowers observed `eta` at small `d` (`d=60: 0.96184`); asymptotic extrapolation to `BLS12-381` (`d = 2^83.19`) is an empirical scaling assumption supported by `17` real prime BLS12 curves spanning `2.4` decades of `d`.
- **4,129,222 Unmasked Real Prime BLS12 Trials (`17` datasets, `d = 60..10,080`, `r = u^4-u^2+1`, `p = ((u-1)^2*r)/3+u` both prime, zero small-int roots `b in [2,19]`, all `fp_fp = 0`; `d=5040` and `d=10080` measured directly on `V65` 42 edges, `chi2/dof` uses `df = nb - 2`):**

| Tier | Curve (`u, d, nc`) | `N` | `eta_MLE +/- SE` | `chi2/dof` (MLE, `df=nb-2`) | `gt_hits / fp_fp` |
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
| `F_r^*/H` | `u=559, d=5040, nc=19,373,822` | 1,048,572 | `0.99886 +/- 0.00103` | `1.695` (df=4) | `1048572/1048572`, `fp_fp=0` |
| `F_r^*/H` | `u=559, d=10080, nc=9,686,911` | 524,286 | `1.00144 +/- 0.00188` | `0.026` (df=1) | `524286/524286`, `fp_fp=0` |

- **Monotonic `1/d` Asymptotic WLS Fit (`4,129,222` trials, `17` datasets):** `eta(d) = (0.99869 +/- 0.00062) + (-2.499 +/- 0.155)/d` (`chi2/dof = 40.19/15 = 2.680`, `sqrt(chi2/dof) = 1.637`; **Birge-adjusted WLS SE = `+/- 0.00102`**). At `BLS12-381` (`d = 2^83.19`), `|b|/d < 10^-24`.
- **Consistent Birge Margins (unrounded WLS):** `0.950: +47.81 sigma` | `0.980: +18.36 sigma` | `0.985: +13.45 sigma` | `0.990: +8.55 sigma` | **`0.994: +4.60 sigma`**.
- **Margins for Declared `eta = 497/500 = 0.994`:** **`+4.60 sigma`** (Birge WLS vs `eta_inf = 0.99869 +/- 0.00102`), **`+4.72 sigma`** (`V65 d=5040`, `0.99886 +/- 0.00103`, `N=1,048,572`), **`+3.96 sigma`** (`V65 d=10,080`, `1.00144 +/- 0.00188`, `N=524,286`). Full sensitivity ladder (`eta = 0.90 / 0.95 / 0.97 / 0.98 / 0.985 / 0.99 / 0.994 / 1.00 / zero_hsc_uncond`) is listed in Section 6.

## 6. Live Cost Breakdown, Sensitivity & Ablations (Primary: `eta = 497/500 = 0.994`, Zero Reserve; `10.5x`/`6x`/`track_b`/`v80` rows use `eta = 19/20 = 0.950`)

- **Zero-Slack `V76Profile` + Honest Collision-Entry Fix (`v76_audit.py:811`) + `v87` DP CT-R8 & 19 Flips:** `CLAIM_RESERVE_NUM = 0`. `PRIMARY_PROF`: `ir_mul_mont = 399`, `ir_tw_gen_pair = 28`, `ir_kummer_cmq10_32b = 4425`, `ir_r8_ct_nobar_p_256e = 2123`, `ir_r8_ct_nobar_m_256e = 2123`, `ir_r8_ct_bar_256e = 2191`; `V80_PROF`: `ir_kummer_cmq10_48b = 4055`, `ir_fold_skip_8e = 7`. `ir_crt10_tab3_4e = 622` billed (`621.5` live-measured), `ir_tab3_emit2_extra = 27` billed (`25.0` live-measured), `ir_ch_walk = 14` (no `-4*12` over-subtraction).

| Bucket | Share (%) | Expected Scalar Ir |
| --- | ---: | ---: |
| `inv_ntt` | `49.893%` | `165297484207032141361648381877` |
| `fwd_ntt` | `31.906%` | `105707669653929258447351002806` |
| `fwd_leaf` | `15.063%` | `49904103393030633447466146788` |
| `crt10_tab5` | `1.969%` | `6524608144632610089491604291` |
| `shard_route` | `0.216%` | `716669184872667410426264687` |
| `bpc_route` | `0.552%` | `1829444071604166614015094321` |
| `chain_hash` | `0.208%` | `689843056948169267727305652` |
| `preproc` | `0.183%` | `605889103182154120522574425` |
| `prologues` | `0.009%` | `30696300373212956983044847` |
| `aux_stream` | `0.000%` | `20971520000` |

| Sensitivity Variant | Exact UB | Claim | Delta vs Primary (mbit) | `p_run_lb` | Peak Node RAM |
| --- | ---: | ---: | ---: | ---: | ---: |
| `primary_v80_wsd6_allct_hsc` | `87.098297` | `87.098297` | `+0.000` | `0.999468508` | 11.4618 EiB |
| `v80_10p5x_b164_above_bday` | `87.157722` | `87.157722` | `+59.425` | `0.999955420` | 11.4928 EiB |
| `v80_6x_b172_above_bday` | `87.156991` | `87.156991` | `+58.694` | `0.999917395` | 11.2976 EiB |
| `v80_track_b_lt256tib_p48` | `87.230917` | `87.230917` | `+132.620` | `0.999472942` | 186.569 TiB |
| `v80_no_ls64_armv80_0ls64` | `87.346017` | `87.346017` | `+247.720` | `0.999468508` | 11.4618 EiB |
| `v80_eta090_conservative` | `87.145892` | `87.145892` | `+47.595` | `0.999468508` | 11.4618 EiB |
| `v80_eta095_conservative` | `87.119929` | `87.119929` | `+21.632` | `0.999468508` | 11.4618 EiB |
| `v80_eta097_calibrated` | `87.109962` | `87.109962` | `+11.665` | `0.999468508` | 11.4618 EiB |
| `v80_eta098_calibrated` | `87.105063` | `87.105063` | `+6.766` | `0.999468508` | 11.4618 EiB |
| `v80_eta0985_calibrated` | `87.102635` | `87.102635` | `+4.338` | `0.999468508` | 11.4618 EiB |
| `v80_eta099_calibrated` | `87.100220` | `87.100220` | `+1.923` | `0.999468508` | 11.4618 EiB |
| `v80_eta0994_calibrated` | `87.098297` | `87.098297` | `+0.000` | `0.999468508` | 11.4618 EiB |
| `v80_eta100_ideal` | `87.095429` | `87.095429` | `-2.868` | `0.999468508` | 11.4618 EiB |
| `v80_zero_hsc_uncond` | `88.924731` | `88.924731` | `+1826.434` | `0.999468508` | 11.4618 EiB |

| Ablation | Exact UB | Claim | Delta vs Primary (mbit) |
| --- | ---: | ---: | ---: |
| `abl_full_v76_baseline` | `87.152420` | `87.152420` | `+54.123` |
| `abl_v78_wsd_parent` | `87.118812` | `87.118812` | `+20.515` |
| `abl_no_v79_allct_inv_untw_ip2b` | `87.111226` | `87.111226` | `+12.929` |
| `abl_no_v79_stride64_tr8_pw` | `87.106098` | `87.106098` | `+7.801` |
| `abl_no_v79_dft6_inv12_untw_fold` | `87.099034` | `87.099034` | `+0.737` |
| `abl_no_v78_kummer_wsd6_cmq10` | `87.114487` | `87.114487` | `+16.190` |
| `abl_no_v78_crt10_tab3_regpin` | `87.101693` | `87.101693` | `+3.396` |
| `abl_no_v78_eval5x3_chain_fuse` | `87.100391` | `87.100391` | `+2.094` |

- **Binding Peak Node RAM:** `13214585870811582448 B` = **`11.4618 EiB/node`** (`2^63.518766 B < 16.0000 EiB/node`, `4.5382 EiB` headroom; `priv_bytes_node = 424147605857452768 B`, exact `TAB3_B157_BYTES_NODE = 4,785,074,605,129,728 B` incl. `2 * P1`, `M5_drop_tab5_from_priv` guard enforced).
- **PR `#7689` Bug A & Bug B + `v87` CT-R8 DP & 19 Flips Closure:** `bug_a_idft6_odd_bar_verified=true` (`idft6_peak=11.6861q`, `fold_mask_peak=13.5685q`), `bug_b_gs_b0_y0_bar_verified=true` (`pw_mont_peak_q_ceil4=21.1976q`, `worst_peak_q_ceil4=23.5833q`, `min_margin_q_floor4=0.4540q >= 0.40q`).

## 7. Assembly Manifest (`19` `.s` Files, `30` Files Total, Dual-Target `clang -Werror -ffixed-x18` PASS)

| File | Bytes | Arch | SHA-256 (prefix) |
| --- | ---: | ---: | ---: |
| `aux_v76_tracka_ls64.s` | `21599` | `armv8.7-a+ls64` | `795b3bc9722b3739...` |
| `cmq10_v69_leaf_ls64.s` | `18638` | `armv8.7-a+ls64` | `34b7be8b40b0df2b...` |
| `crt10_tab5_v76_ls64.s` | `25758` | `armv8.7-a+ls64` | `e2cb29037544863b...` |
| `crt10_tab5_v76_v80.s` | `30234` | `armv8-a` | `3b6980b41850ae91...` |
| `dft12_v76_18x_1mul_ls64.s` | `23149` | `armv8.7-a+ls64` | `0dc763faffb86b09...` |
| `dft6_fold36_v76_ls64.s` | `22333` | `armv8.7-a+ls64` | `5859d0a385b7fe09...` |
| `fp381_v69_red_kum_ls64.s` | `16193` | `armv8.7-a+ls64` | `a5d0847132984761...` |
| `fp381_v76_eval5_leaf_ls64.s` | `50673` | `armv8.7-a+ls64` | `d8b97a693085b143...` |
| `fp381_w11_leaf_v80.s` | `58949` | `armv8-a` | `e568adfd3ffe1679...` |
| `inv12_v76_1mul_tw_crt10_ls64.s` | `29727` | `armv8.7-a+ls64` | `51ed6c43829cb490...` |
| `ntt_v65_16x_tr8_u4_ls64.s` | `36996` | `armv8.7-a+ls64` | `fe819784e8d63da0...` |
| `ntt_v65_16x_v80.s` | `36409` | `armv8-a` | `c6e6dffb06659305...` |
| `ntt_v76_18x_loc_idft6_ls64.s` | `60352` | `armv8.7-a+ls64` | `13baf22360d1926f...` |
| `ntt_w13_madd_v80.s` | `16816` | `armv8-a` | `45e796ee759b3dad...` |
| `r8_v65_16x_ct_bar_u4_ls64.s` | `50039` | `armv8.7-a+ls64` | `7c5d4ac08bff99e2...` |
| `r8_v65_16x_ct_nobar_u4_ls64.s` | `48541` | `armv8.7-a+ls64` | `649e6085b4dc5685...` |
| `r8_v65_16x_gs_u4_ls64.s` | `49961` | `armv8.7-a+ls64` | `43714ea1baa6e3b5...` |
| `r8_v65_16x_untw_u2_ls64.s` | `32747` | `armv8.7-a+ls64` | `3ac54cca30977f3e...` |
| `r8_v69_16x_ct_nobar_m_u4_ls64.s` | `48566` | `armv8.7-a+ls64` | `62885d4846adcbb0...` |

## 8. Verification Commands

```bash
echo '{"quick": true, "mode": "default"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
echo '{"quick": true, "mode": "kernels"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
echo '{"quick": false, "mode": "verify"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
```
