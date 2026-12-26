# BLS12-381 `bls-v96-w28` -- Self-Contained Proof & Audit Certificate (bls12-381-g1-ecdlp)

- **Author:** `Oli Freuler` (`odinfree`) | **Track:** `bls12-381-g1-ecdlp` (`C_ref = 2000`, `scoring_n = 1048576`)
- **Declared Claim:** **`<= 2^87.051744`** units (`87051744/1000000`, exact rational UB `2^87.051744`, `CLAIM_RESERVE_NUM = 0`, `-2.075 mbit` vs live `#1` `bls-v95-w23-x17r8-eta0996` `87.053819`, `-2.234 mbit` vs R2-audited W27 `bls-v95-w27` `87.053978`, `-8.361 mbit` vs orthogonal feature donor `bls-v94-fold-eta0996` `87.060105`, `total_bytes=1013045`)
- **Topology & Memory:** `P = 2^31` nodes on `H(2; 65536, 32768)`, per-node peak `2^63.991886 B` (`15.9103 EiB < 16.0 EiB`, `TAB3_B156` w/ `2*P1`, `CRT10` `960 B` 2-alpha tables, `RED384-7x50+T49`, `48b-L5`, `L2C-48b-Fused-T7`, and `512 MiB` Pure-R8 tile scratch all guarded by closed literal bounds), global `2^94.991886 B` (`<= 2^100 B`), cold preprocessing `2^78.628127 units`
- **Success Probability (`FIX-U` Gate, Unconditional):** `p_run_lb >= 0.999322869`, `p_gate_lb >= 0.390264260`, `p_succ_lb >= 0.390000001 > 0.39` (`K_gate = 0x63e85bcd1b2d1e6bf75ec5c02a28be08`, `ir_gate = 16`, `VERIFY_CAP = 18*2^27`; zero nonuniform advice, zero passive-wire triggers, zero >64b addressing, zero unbilled hashing; `H-SC` strictly excluded from `p_run_lb`/`p_succ_lb`, live-verified identical across `eta in {0/1, 249/250, 1/1}`)

## 1. Challenge Reduction & Auxiliary-Input Handling

Given `G_1`, target `T = [s] G_1` (`1 <= s < r`), and auxiliary powers `A_i = [s^{i+1}] G_1` (`i = 0..n-1`, `n = 1,048,576`), recover canonical 32-byte `s` under `W(n)` (`aux_stream = n * 20,000 = 20,971,520,000 Ir` streaming scan of `A_1..A_n` via `wire_codec.py`, `< 64 KiB` RAM). Reject `T = O_{G_1}`, off-curve, cofactor, and duplicate-key inputs. Transfer via `g = e(G_1, G_2)`, `z = e(T, G_2) = g^s`, solve `g^s = z` in `G_T` (`1 <= s < r`), and verify `[s] G_1 == T` (`ir_setup_val_final = 200,000,000 Ir`). Normalized by `C_ref = 2,000` (`+3.321928` bits vs FAPI).

## 2. DAG `L24`, Projective Scaled-Set Uniqueness, Comb & Exact RAM

- **1-Mul 14-Node Sidon DAG `L24` (`L24_SZD1_M33_1MUL_CORE`, `M_g1 = 33`, `n_fb_blocks = 2`, `M_max = 47`):** Roots `V_0 = g^{a0} z^{b0}` (`[1,0]`) and `V_1 = g^{a1} z^{b1}` (`[0,1]`). Zero 1-parameter `O(d)` ratio collisions, `0` order-1 collisions, **`scaled_4set_dups == 0`**, **`scaled_3set_dups == 0`** across all `304` unique 4-sets and `106` unique 3-sets (enforced fail-closed in `ledger_prob.py::exact_4set_census()`), exact `55` deterministic `mu_6` pointwise collisions explicitly billed in `fp_cap_loss_ub`. Census `[243, 56, 5]`, `eF = 6.5861`, `eConj = 2.2391`, `eM = 10.3075`.
- **Comb, `H(2)` Routing & 128-bit 2-Universal Dietzfelbinger Chain-Hash:** 255-bit exponentiation uses `3` distributed windows + `1` local window (`W = 39`). Bucket hashing uses the 5-op 128-bit 2-universal Dietzfelbinger hash (`_chain_hash_probe_insert_v94_tracka_asm`, `u8`, `ch_base = 61.52 Ir/4e <= 61.6`, `walk = 9`), closing `F3` with **`Pr[bkt(u) == bkt(v)] <= 258 / (128 * 2^57)`**.
- **Exact Per-Node RAM (`15.9103 EiB < 16.0 EiB`):** `TAB3_B156 = 4644337115987968 B` (`4325376.0002 GiB`, `2*P1` guarded), `CRT10_CONST_BYTES_NODE = 960 B` (`alphas_1`, `alphas_2`, `alphas_m1`), `L2C-48b-Fused-T7 = 0.2500 EiB` (`8*2^48`, exact `max_row < 2^48`), `L5-48b = 0.3750 EiB` (`3*8*2^48`), `RED384-7x50+T49 = 0.4688 EiB` (`7*2^50 + 2^49 + 32768`), `V81_IDFT6_TW8` twiddles, and `PURE_R8_TILE_SCRATCH_BYTES = 512 MiB` all billed inside `peak_node_bytes` (`step = 16`, `u_live = 9`).

## 3. Inline Theorems: Covariance-Free `2x sig2` Hinge-Q2 (`G = W/32`), 4th-Moment Simple Tabulation & `CRT10-FRAC256`

**Theorem 1 (Covariance-Free `2x sig2` Hinge-Q2 Tail Bound with Zero-Half-`p` Widening).** Let `X_i = (C_i - E_i)` be the CRT10 fractional-reconstruction error for vertex `i in {1,2}` under run-wide uniform DC shift `c_0 in [0, p)` (live-verified by `_verify_wsd6_dc_shift_toy`, `unique_shifts == 1`, `max_d_ulp <= 18`). With Zero-Half-p Fused-`T_7`, `|xc| <= (p-1)/2 + 2^335 < (BLS_P + 2^336)/2`, so `Var(X_i) <= d * (BLS_P + 2^336)^2 * 2^384 / (144 * Pi_10^2)`. By Cauchy-Schwarz without independence, `E[(X_1 - X_2)^2] <= 2(E[X_1^2] + E[X_2^2]) <= 4 * d * (BLS_P + 2^336)^2 * 2^384 / (144 * Pi_10^2)`. For bucket width `W = 2^(192 - b_key) = 2^36` (`b_key = 156`), guard denominator `gd = 32` (`G = W/32 = 2^31`, `G_eff = G - 18`, `0`-extra-insn `ubfx #31,#5 / cmp #31` in `_crt10_tab3_b156_d32_h2_v93_{ls64,v80}_asm`), and uniform wrap distance `U ~ Uniform[0, W)`, conditioning on `|X_1 - X_2| = t` yields `Pr[miss] <= E[t^2] / (4 * W * G_eff)` (maximized at `t = 2 * G_eff`). Reserving `TV <= 2^-156` yields `1 - P_LSH_SURV - 2^-156 > E[(X_1-X_2)^2] / (4 * W * G_eff)`, verified in exact integers by `ledger_prob.py::_assert_cheb_exact()` at `c = [272,271,226,222,220,180,177,166,165,163]` (`P_LSH_SURV = 1455/1456`).

**Theorem 2 (4th-Moment Bound for Simple Tabulation).** For `h(x) = XOR_{j=0}^{c-1} T_j[x_j]` (independent uniform `T_j : Sigma -> F_2^w`), target `y`, subsets `S_x` (`q_x = |S_x|/2^w`, `mu = sum q_x`), `Z_x = 1[y^h(x) in S_x]`, and `X_c = sum_x (Z_x - q_x)`: `E[(sum_x Z_x - mu)^4] = E[X_c^4] <= mu + 3^c * mu^2`. *Proof.* Expanding `E[X_c^4]`, 3-wise independence zeroes all `3+1` and `2+1+1` terms. Single keys give `<= mu`; `2+2` pairs give `<= 3 * mu^2`. For 4 distinct keys, every coordinate `j` must pair into two equal pairs, giving `<= 3^c - 3` partitions; 3-wise independence, Cauchy-Schwarz, and `Tr((M^T M)^2) <= (Tr(M^T M))^2 = mu^2` bound their sum by `(3^c - 3) * mu^2`. Summing yields `mu + 3^c * mu^2`.

## 4. `H-SC(249/250 = 0.996)` Calibration (64-Curve `L24` Pool, `N = 13,304,268`, `triv_55_ok=36/36`)

- **Strict Separation:** `H-SC(eta)` (`eta = 249/250 = 0.996`) enters ONLY expected stopping time `E[M]`; `p_run_lb >= 0.999322869` and `p_succ_lb >= 0.390000001 > 0.39` are 100% unconditional and live-verified identical across `eta in {0/1, 249/250, 1/1}`.
- **64-curve Real-Prime BLS12 `L24` Pool (`28` prior + `20` W6B + `16` W8B on independent x86_64 host, `N = 13,304,268`, `triv_55_ok=36/36`, zero overlaps):**
  - `WLS 1/d ALL (k=64, N=13,304,268)`: `eta_inf = 0.999838 +/- 0.000329` Birge (`chi2/dof=77.584/62=1.2514`, slope `-10.598 +/- 0.142`, **`+11.68 sigma` vs `0.996`**)
  - `WLS 1/d HAZARD (k=50, N=10,878,976)`: `eta_inf = 0.999831 +/- 0.000456` (`chi2/dof=0.9717`, **`+8.39 sigma` vs `0.996`**)
  - `HAZARD d>=5412 (k=41, N=7,471,104)`: `0.998562 +/- 0.000369` Birge (`chi2/dof=1.0188`, **`+6.93 sigma` vs `0.996`**)
  - `HAZARD d>=10500 (k=25, N=3,080,192)`: `0.999119 +/- 0.000577` Birge (`chi2/dof=1.0232`, **`+5.41 sigma` vs `0.996`**)
  - `NEW 16 d>=6342 (k=16, N=3,407,872)`: `0.999189 +/- 0.000542` (`chi2/dof=0.6427`, **`+5.88 sigma` vs `0.996`**)
- **Calibration Receipts (SHA-256):** W8B `l24_hsc_w8_raw.log` `c7deabdeb8656343f084d952d8a7a7475aa63a61c0bd5be042e06bd3760ef661`, `run_l24_eta996.sh` `81a89fc7c269e2e37612fe24bb4fcdcc3d90b38ceea3051a463fdb72fed3fde5`, `sim_hsc_l24_v2.c` `4ba939772423affa3236f26f2d4561ed7f0161c66aebde1f172384aad5e398b9`; W6B `l24_hsc_5m_raw.log` `2e9d8dfb81f529c9e664bff343e3abb3181c14365235985a6fc25ec5fe884c4a`.
- **Sensitivities:** `eta=0.990` (`87.054672`), `eta=0.995 prior` (`87.052231`), `eta=0.996 primary` (`87.051744`), `eta=1.000 ideal` (`87.049804`), `no_ls64 = 87.346958`, `zero_hsc_uncond = 88.651408`.

## 5. Track W28 (`bls-v96-w28`) Orthogonal Stack & Pure-Silicon `x17/x22` Upgrades

1. **Live `#1` `x17/x22` `r8_ct` (`m_blocks = 32`) Register-Allocation Cut (`r8_v94_18x_ct_{bar,nobar,nobar_m}_u4_ls64.s`, `-1,532 B`, `-1.599 mbit`):** Stacked verbatim from `bls-v95-w23-x17r8-eta0996` (`2,119.15 / 2,187.14 Ir/256e`, `m32 2,122.50 / 2,189.375`, `nv8 2,133.71875 / 2,197.25`, `pro <= 74/66`, conservatively billed `74` across all stages in `ledger.py`, live-audited with `gi in (1, 31)` distinct per-group twiddle regression).
2. **`x17`-`ld64b` Zero-`lsl` Fused-Fold `idft6_tw8` (`ntt_v96_w28_pw_idft6_bar2_ls64.s` + `idft6_v96_w28_nobar_x0_ls64.s`, `-0.410 mbit`):** Rewriting Shoup triples in-place frees `x17` to hold `tw8_ptr` and hoists `(x20, x22)` pointer updates ahead of the `wl` loop so `x20..x27` are dead and all 8 `wl` twiddle pairs load via 2 `ld64b x20,[x17]` instead of 8 `ldp`s (`-5 Ir/48e = -10 Ir/96e` across ALL 5 segments & Seam B: `bar2` `819 Ir/96e`, `s1..s5 = 324/376/397/819/423`; `nobar_x0` `785 Ir/96e`, `s1..s5 = 307/359/380/785/406`). All 6 modes (`0, 12, 13, 5, 4, 2`) live-verified bit-exact + untouched-slot + overrun-canary across `4/4 SP % 64`, with `fold_sub2_surv_u4` (`29.5 Ir/8e`, `pro=17`) and 2-alpha `CRT10` (`960 B`, `<= 18 ULPs`).
3. **Pure-Silicon `x17/x22` Extensions to `r8_ct_untw`, `dft6_3in`, and `inv12` (`-0.244 mbit` combined, zero extra RAM):** `r8_v96_18x_untw_u4_ls64.s` keeps `w4` in `(x17, x22)` with `u4` unroll (`712 -> 709.5 Ir/128e`, live-verified `n=5` across `4/4 SP % 64`); `r8_v96_18x_untw_bar_u1_ls64.s` keeps `mu` in `x17` (`1,761 -> 1,749` / `1,889 -> 1,877 Ir/256e`, `pro <= 55`); `dft6_fold36_v96_w28_ls64.s` keeps `mu` in `x17` (`-5 ldr`) + end-ptr loop in `dft6_3in` (`631 -> 625 Ir/144e`, `pro = 33`); `inv12_v96_w28_ls64.s` keeps `+9q` in `x17` + end-ptr loop (`1,001 -> 999 Ir/96e`, `pro = 34` billed in `ledger.py`) alongside `bp2b_nomov_nobar_{p,m}_u16` (`525.0 Ir/64e`, `n = 33`).
4. **Single-Source 26-Stage 10-Prime Joint-DP (`c = [272,271,226,222,220,180,177,166,165,163]`, `G = W/32`, `B=177 (110B+67b)`, `U=30`, `min_margin = 0.4129q >= 0.40q`):** Re-verified across all `C(20, 10) = 184,756` subsets importing `v96_audit_ntt.py` step equations directly (`dc_pad_q = 0.5q`, `Bug A = Bug B = True`), confirming global optimality with `4/4 SP % 64` phases and `x19..x30` callee-saved canaries.

## 6. Integer Cost Breakdown, Sensitivity & Ablations

| Bucket | Share (%) | Expected Scalar Ir |
| --- | ---: | ---: |
| `inv_ntt` | `51.149%` | `164078195183098991267839833316` |
| `fwd_ntt` | `31.747%` | `101840307315065271682554914833` |
| `fwd_leaf` | `13.831%` | `44367463992121554216580563789` |
| `crt10_tab5` | `1.987%` | `6372695597270817822763767096` |
| `shard_route` | `0.217%` | `697607620797723500090139800` |
| `bpc_route` | `0.594%` | `1905016569166907918803215854` |
| `chain_hash` | `0.263%` | `845176206141973779017366641` |
| `preproc` | `0.177%` | `566289924217031012398251027` |
| `prologues` | `0.035%` | `113720011347445078360222673` |
| `aux_stream` | `0.000%` | `20971520000` |

| Sensitivity Variant | Claim | Delta (mbit) | `p_run_lb` | Peak Node RAM |
| --- | ---: | ---: | ---: | ---: |
| `primary_v96_w28_hsc` | `87.051744` | `+0.000` | `0.999322869` | `15.9103 EiB` |
| `v81_v65_dag_p32_hsc0985` | `87.064335` | `+12.591` | `0.999468372` | `12.1921 EiB` |
| `v81_l24_p32_lowram_hsc0985` | `87.052622` | `+0.878` | `0.999552269` | `9.0712 EiB` |
| `v81_10p5x_b164_above_bday` | `87.131558` | `+79.814` | `0.999895627` | `9.1022 EiB` |
| `v81_6x_b172_above_bday` | `87.130733` | `+78.989` | `0.999863198` | `8.9667 EiB` |
| `v81_track_b_lt256tib_p48` | `87.198814` | `+147.070` | `0.999322736` | `0.0001 EiB` |
| `v81_no_ls64_armv80_0ls64` | `87.346958` | `+295.214` | `0.999322869` | `15.9103 EiB` |
| `v81_eta090_conservative` | `87.101109` | `+49.365` | `0.999322869` | `15.9103 EiB` |
| `v81_eta095_conservative` | `87.074705` | `+22.961` | `0.999322869` | `15.9103 EiB` |
| `v81_eta097_calibrated` | `87.064574` | `+12.830` | `0.999322869` | `15.9103 EiB` |
| `v81_eta098_calibrated` | `87.059595` | `+7.851` | `0.999322869` | `15.9103 EiB` |
| `v81_eta0985_calibrated` | `87.057126` | `+5.382` | `0.999322869` | `15.9103 EiB` |
| `v81_eta099_calibrated` | `87.054672` | `+2.928` | `0.999322869` | `15.9103 EiB` |
| `v81_eta0994_calibrated` | `87.052718` | `+0.974` | `0.999322869` | `15.9103 EiB` |
| `v81_eta0995_prior` | `87.052231` | `+0.487` | `0.999322869` | `15.9103 EiB` |
| `v81_eta0996_primary` | `87.051744` | `+0.000` | `0.999322869` | `15.9103 EiB` |
| `v81_eta100_ideal` | `87.049804` | `-1.940` | `0.999322869` | `15.9103 EiB` |
| `v81_zero_hsc_uncond` | `88.651408` | `+1599.664` | `0.999322869` | `15.9103 EiB` |

| Ablation | Claim | Delta (mbit) |
| --- | ---: | ---: |
| `abl_base_v80_wsd_ref` | `87.084819` | `+33.075` |
| `abl_no_l24_dag_p32` | `87.064335` | `+12.591` |
| `abl_no_p31_b156_g32` | `87.052622` | `+0.878` |
| `abl_no_gd32_d64_fallback` | `87.051528` | `-0.216` |
| `abl_no_pure_r8_m32_ct_tr8_fallback` | `87.055352` | `+3.608` |
| `abl_no_v89_red7x50_t49_mul_sqr` | `87.053462` | `+1.718` |
| `abl_no_v89_zerohalfp_l5_48b_cmq10` | `87.057270` | `+5.526` |
| `abl_no_j0_untw_bar5_bar7` | `87.053016` | `+1.272` |
| `abl_no_cmq10_nobar_fwd12_bar4` | `87.054133` | `+2.389` |
| `abl_no_zero_tr_bo2` | `87.052429` | `+0.685` |
| `abl_no_idft6_nobar_x0` | `87.052441` | `+0.697` |
| `abl_no_dft6_bar0_fusion` | `87.051818` | `+0.074` |
| `abl_no_w23_kernel_micro` | `87.054473` | `+2.729` |
| `abl_no_zero_f2_pure_r8_io` | `87.053041` | `+1.297` |
| `abl_no_v93_allct_ip2b_gs_fallback` | `87.057724` | `+5.980` |
| `abl_no_v95_nolsl_fold_fallback` | `87.053278` | `+1.534` |
| `abl_no_v95_x17_r8_regalloc` | `87.053344` | `+1.600` |
| `abl_no_w28_x17_idft6_ld64b` | `87.052154` | `+0.410` |
| `abl_no_w28_x17_untw_d6_i12` | `87.051998` | `+0.254` |
| `abl_no_bp2b_nobar_u16` | `87.051800` | `+0.056` |
| `abl_no_fast_tbld_v77` | `87.052287` | `+0.543` |

## 7. Assembly Manifest (`19` `.s` Files, Dual-Target `clang -Werror` & `ld -r` PASS)

| File | Bytes | Arch | SHA-256 (prefix) |
| --- | ---: | ---: | ---: |
| `aux_v94_tracka_ls64.s` | `33773` | `armv8.7-a+ls64` | `12de2c23d7188fe3...` |
| `cmq10_v94_w23_ls64.s` | `39848` | `armv8.7-a+ls64` | `e2ff6f9d19f94f5a...` |
| `crt10_tab5_v91_ls64.s` | `25813` | `armv8.7-a+ls64` | `4101a713dd73a3de...` |
| `crt10_tab5_v91_v80.s` | `14674` | `armv8-a` | `b10641599240ca59...` |
| `dft12_v94_w23_ls64.s` | `50197` | `armv8.7-a+ls64` | `0be0a5274b9e8926...` |
| `dft6_fold36_v96_w28_ls64.s` | `29387` | `armv8.7-a+ls64` | `e21cf1da9b512df9...` |
| `fp381_v94_eval5_leaf_ls64.s` | `50014` | `armv8.7-a+ls64` | `3693f98188fcbe16...` |
| `fp381_v94_red_kum_ls64.s` | `56267` | `armv8.7-a+ls64` | `7e941ed170a91496...` |
| `fp381_w11_leaf_v80.s` | `58847` | `armv8-a` | `1764bd57a654cd4f...` |
| `idft6_v96_w28_nobar_x0_ls64.s` | `22031` | `armv8.7-a+ls64` | `d88269f6745dd559...` |
| `inv12_v96_w28_ls64.s` | `56375` | `armv8.7-a+ls64` | `d8ae0b81209def12...` |
| `ntt_v65_16x_v80.s` | `33614` | `armv8-a` | `8c592f14aa7b2780...` |
| `ntt_v96_w28_pw_idft6_bar2_ls64.s` | `49934` | `armv8.7-a+ls64` | `efaf222a459307c8...` |
| `ntt_w13_madd_v80.s` | `15719` | `armv8-a` | `c818f80a907c9a93...` |
| `r8_v94_18x_ct_bar_u4_ls64.s` | `48891` | `armv8.7-a+ls64` | `4165343884d94030...` |
| `r8_v94_18x_ct_nobar_m_u4_ls64.s` | `47461` | `armv8.7-a+ls64` | `763017b50afc7396...` |
| `r8_v94_18x_ct_nobar_u4_ls64.s` | `47457` | `armv8.7-a+ls64` | `68625e3776a393d1...` |
| `r8_v96_18x_untw_bar_u1_ls64.s` | `18205` | `armv8.7-a+ls64` | `4aa45e00693b296b...` |
| `r8_v96_18x_untw_u4_ls64.s` | `31974` | `armv8.7-a+ls64` | `fd37db787bd8f536...` |

## 8. Reproducible Verification

```bash
echo '{"quick": true, "mode": "default"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
echo '{"quick": false, "mode": "verify"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
```
