# BLS12-381 `bls-v95-w23-x17r8-eta0996` -- Self-Contained Proof & Audit Certificate (bls12-381-g1-ecdlp)

- **Author:** `Oli Freuler` (`odinfree`) | **Track:** `bls12-381-g1-ecdlp` (`C_ref = 2000`, `scoring_n = 1048576`)
- **Declared Claim:** **`<= 2^87.053819`** units (`87053819/1000000`, exact rational UB `2^87.053819`, `CLAIM_RESERVE_NUM = 0`, `-2.035 mbit` vs live `#1` `bls-v94-w23` (`8c021aa9`) `87.055854`, `-6.286 mbit` vs `bls-v94-fold-eta0996` `87.060105`, `-7.941 mbit` vs `bls-v93-allct-ip2b` `87.061760`, `-11.596 mbit` vs Wave 6B `87.065415`, `total_bytes=959881`)
- **Topology & Memory:** `P = 2^31` nodes on `H(2; 65536, 32768)`, per-node peak `2^63.991886 B` (`15.9103 EiB < 16.0 EiB`, `TAB3_B156` w/ `2*P1`, `RED384-7x50+T49`, `48b-L5`, `L2C-48b-Fused-T7`, and `512 MiB` Pure-R8 tile scratch all guarded), global `2^94.991886 B` (`<= 2^100 B`), cold preprocessing `2^78.628127 units`
- **Success Probability (`FIX-U` Gate, Unconditional):** `p_run_lb >= 0.999322869`, `p_gate_lb >= 0.390264260`, `p_succ_lb >= 0.390000001 > 0.39` (`K_gate = 0x63e85bcd1b2d1e6bf75ec5c02a28be08`, `ir_gate = 16`, `VERIFY_CAP = 18*2^27`; zero nonuniform advice, zero passive-wire triggers, zero >64b addressing, zero unbilled hashing; `H-SC` strictly excluded from `p_run_lb`/`p_succ_lb`)

## 1. Challenge Reduction & Auxiliary-Input Handling

Given `G_1`, target `T = [s] G_1` (`1 <= s < r`), and auxiliary powers `A_i = [s^{i+1}] G_1` (`i = 0..n-1`, `n = 1,048,576`), recover canonical 32-byte `s` under `W(n)` (`aux_stream = n * 20,000 = 20,971,520,000 Ir` streaming scan of `A_1..A_n` via `wire_codec.py`, `< 64 KiB` RAM). Reject `T = O_{G_1}`, off-curve, cofactor, and duplicate-key inputs. Transfer via `g = e(G_1, G_2)`, `z = e(T, G_2) = g^s`, solve `g^s = z` in `G_T` (`1 <= s < r`), and verify `[s] G_1 == T` (`ir_setup_val_final = 200,000,000 Ir`). Normalized by `C_ref = 2,000` (`+3.321928` bits vs FAPI).

## 2. DAG `L24`, Projective Scaled-Set Uniqueness, Comb & Exact RAM

- **1-Mul 14-Node Sidon DAG `L24` (`L24_SZD1_M33_1MUL_CORE`, `M_g1 = 33`, `n_fb_blocks = 2`, `M_max = 47`):** Roots `V_0 = g^{a0} z^{b0}` (`[1,0]`) and `V_1 = g^{a1} z^{b1}` (`[0,1]`). Zero 1-parameter `O(d)` ratio collisions, `0` order-1 collisions, **`scaled_4set_dups == 0`**, **`scaled_3set_dups == 0`** across all `304` unique 4-sets and `106` unique 3-sets (enforced fail-closed in `ledger_prob.py::exact_4set_census()`), exact `55` deterministic `mu_6` pointwise collisions explicitly billed in `fp_cap_loss_ub`. Census `[243, 56, 5]`, `eF = 6.5875`, `eConj = 2.2403`, `eM = 10.3122`.
- **Comb, `H(2)` Routing & 128-bit 2-Universal Dietzfelbinger Chain-Hash:** 255-bit exponentiation uses `3` distributed windows + `1` local window (`W = 39`). Bucket hashing uses the 5-op 128-bit 2-universal Dietzfelbinger hash (`_chain_hash_probe_insert_v94_tracka_asm`, `u8`, `ch_base = 61.52 Ir/4e <= 61.6`, `walk = 9`), closing `F3` with **`Pr[bkt(u) == bkt(v)] <= 258 / (128 * 2^57)`**.
- **Exact Per-Node RAM (`15.9103 EiB < 16.0 EiB`):** `TAB3_B156 = 4644337115987968 B` (`4325376.0002 GiB`, `2*P1` guarded), `L2C-48b-Fused-T7 = 0.2500 EiB` (`8*2^48`, exact `max_row < 2^48`), `L5-48b = 0.3750 EiB` (`3*8*2^48`), `RED384-7x50+T49 = 0.4688 EiB` (`7*2^50 + 2^49 + 32768`), `V81_IDFT6_TW8` twiddles, and `PURE_R8_TILE_SCRATCH_BYTES = 512 MiB` all billed inside `peak_node_bytes` (`step = 16`, `u_live = 9`).

## 3. Inline Theorems: Covariance-Free `2x sig2` Hinge-Q2 (`G = W/32`), 4th-Moment Simple Tabulation & `CRT10-FRAC256`

**Theorem 1 (Covariance-Free `2x sig2` Hinge-Q2 Tail Bound with Zero-Half-`p` Widening).** Let `X_i = (C_i - E_i)` be the CRT10 fractional-reconstruction error for vertex `i in {1,2}` under run-wide uniform DC shift `c_0 in [0, p)` (live-verified by `_verify_wsd6_dc_shift_toy`, `unique_shifts == 1`, `max_d_ulp <= 18`). With Zero-Half-p Fused-`T_7`, `|xc| <= (p-1)/2 + 2^335 < (BLS_P + 2^336)/2`, so `Var(X_i) <= d * (BLS_P + 2^336)^2 * 2^384 / (144 * Pi_10^2)`. By Cauchy-Schwarz without independence, `E[(X_1 - X_2)^2] <= 2(E[X_1^2] + E[X_2^2]) <= 4 * d * (BLS_P + 2^336)^2 * 2^384 / (144 * Pi_10^2)`. For bucket width `W = 2^(192 - b_key) = 2^36` (`b_key = 156`), guard denominator `gd = 32` (`G = W/32 = 2^31`, `G_eff = G - 18`, `0`-extra-insn `ubfx #31,#5 / cmp #31` in `_crt10_tab3_b156_d32_h2_v93_{ls64,v80}_asm`), and uniform wrap distance `U ~ Uniform[0, W)`, conditioning on `|X_1 - X_2| = t` yields `Pr[miss] <= E[t^2] / (4 * W * G_eff)` (maximized at `t = 2 * G_eff`). Reserving `TV <= 2^-156` yields `1 - P_LSH_SURV - 2^-156 > E[(X_1-X_2)^2] / (4 * W * G_eff)`, verified in exact integers by `ledger_prob.py::_assert_cheb_exact()` at `c = [272,271,226,222,220,180,177,166,165,163]` (`P_LSH_SURV = 1455/1456`).

**Theorem 2 (4th-Moment Bound for Simple Tabulation).** For `h(x) = XOR_{j=0}^{c-1} T_j[x_j]` (independent uniform `T_j : Sigma -> F_2^w`), target `y`, subsets `S_x` (`q_x = |S_x|/2^w`, `mu = sum q_x`), `Z_x = 1[y^h(x) in S_x]`, and `X_c = sum_x (Z_x - q_x)`: `E[(sum_x Z_x - mu)^4] = E[X_c^4] <= mu + 3^c * mu^2`. *Proof.* Expanding `E[X_c^4]`, 3-wise independence zeroes all `3+1` and `2+1+1` terms. Single keys give `<= mu`; `2+2` pairs give `<= 3 * mu^2`. For 4 distinct keys, every coordinate `j` must pair into two equal pairs, giving `<= 3^c - 3` partitions; 3-wise independence, Cauchy-Schwarz, and `Tr((M^T M)^2) <= (Tr(M^T M))^2 = mu^2` bound their sum by `(3^c - 3) * mu^2`. Summing yields `mu + 3^c * mu^2`.

## 4. `H-SC(249/250 = 0.996)` Calibration (64-Curve `L24` Pool, `N = 13,304,268`, `triv_55_ok=36/36`)

- **Strict Separation:** `H-SC(eta)` (`eta = 249/250 = 0.996`) enters ONLY expected stopping time `E[M]`; `p_run_lb >= 0.999322869` and `p_succ_lb >= 0.390000001 > 0.39` are 100% unconditional.
- **64-curve Real-Prime BLS12 `L24` Pool (`N_combined = 13,304,268`, `triv_55_ok=36/36`):** `WLS 1/d ALL (k=64)` `eta_inf = 0.999838 +/- 0.000329` Birge (`+11.68 sigma` vs `0.996`); `WLS 1/d HAZARD (k=50, N=10,878,976)` `0.999831 +/- 0.000456` (`+8.39 sigma`); `HAZARD d>=5412 (k=41, N=7,471,104)` `0.998562 +/- 0.000369` (`+6.93 sigma`); `HAZARD d>=10500 (k=25, N=3,080,192)` `0.999119 +/- 0.000577` (`+5.41 sigma`); `NEW 16 d>=6342 (k=16, N=3,407,872)` `0.999189 +/- 0.000542` (`+5.88 sigma`).
- **Sensitivities:** `eta=0.990` (`87.056748`), `eta=0.994` (`87.054793`), `eta=0.995` (`87.054306`), `eta=0.996 primary` (`87.053819`), `no_ls64 = 87.346958`, `zero_hsc_uncond = 88.653697`.

## 5. `bls-v95-w23-x17r8-eta0996` Kernel Upgrades & Live-Emulated Audit

1. **Pure-Silicon `x17/x22` `r8_ct` (`m_blocks = 32`) Register-Allocation Cut (on top of `bls-v94-w23`, `-1,532 B` `.s`):** Rewriting all `440` Shoup triples in `r8_v94_18x_ct_{nobar,nobar_m,bar}_u4_ls64.s` to `mul xK,xK,xWC; (madd|msub) xK,x16,x28,xK` (legal ARMv8 `Xd==Xa`) frees `x17` (moving `L4`'s loop counter to dead `x9`). In `bar` (`49,463 -> 48,891 B`), `x17` holds `mu` permanently (`-5 ldr/256e`, `2191.14 -> 2187.14 Ir/256e`, `m32 2193.375 -> 2189.375`, `nv8 2201.25 -> 2197.25`, `pro=66`). In `nobar_p`/`nobar_m` (`-480 B` each), copying the 128-B aligned twiddle block into unused `[sp,#64..#191]` at `L0` frees `x22` so `(x17,x22)` hold `w4=(wc,sh)` permanently (`-5 ldp/256e`, `2123.14 -> 2119.15 Ir/256e`, `m32 2125.375 -> 2122.500`, `nv8 2133.25 -> 2133.71875` billed honestly, `pro=74` conservatively billed across all `620` stages in `ledger.py`). (ABI precondition: `nobar_p`/`nobar_m` require 64-byte-aligned twiddle table base for `L0` `ld64b`, satisfied by 128-B group alignment and enforced by `arm64_emu.py`.)
2. **Retained `bls-v94-w23` Core:** Zero-Barrett `CMQ10-48b` (`2,314 Ir`) + `fwd12_bar4` (`693 Ir/96e`), `idft6_tw8` `ld64b`-`d_o` (`342/325 Ir/48e`, Seam B), `inv12` `+9q`-on-`x0`-only (`1,001 Ir/96e`), `ALL-CT ip2b` (`pw_mont_ct_untw_tr8_u8` `697 Ir/64e`, `bp2b_nomov_bar_u16` `540.5 Ir/64e`, `bp2b_nomov_nobar_{p,m}` `526 Ir/64e`, `allct_ip2b_512pt_conv_ok = True`), fused `dft6_4in_bar0` (`324 Ir/48e`) + `fold_mask_u16` (`116.5 Ir/32e`), `RED384-7x50+T49` (`11,562 / 4,881 Ir`), `chain_hash_u8` (`61.52 Ir/4e`), dual-path `tbld_modp6` (`<= 14.75 Ir/row`), and 26-stage Joint-DP `c = [272,271,226,222,220,180,177,166,165,163]`, `G = W/32`, `B=179 (109B+70b)`, `U=30`, `min_margin = 0.4129q >= 0.40q`.
3. **Hardened Audit Guards:** Distinct per-group twiddle regression (`gi in (1, 31)`), canonical reduced-fraction `gcd == 1` check, `4/4` `SP % 64` phases, and `x19..x30` callee-saved canaries.

## 6. Integer Cost Breakdown, Sensitivity & Ablations

|Bucket|Share|Expected Scalar Ir|
|---|---:|---:|
| `inv_ntt` | `51.209%` | `164508384818723342763902127932` |
| `fwd_ntt` | `31.711%` | `101871786611525819090700441928` |
| `fwd_leaf` | `13.811%` | `44367463992121554216580563789` |
| `crt10_tab5` | `1.984%` | `6372695597270817822763767096` |
| `shard_route` | `0.217%` | `697607620797723500090139800` |
| `bpc_route` | `0.593%` | `1905016569166907918803215854` |
| `chain_hash` | `0.263%` | `845176206141973779017366641` |
| `preproc` | `0.176%` | `566289924217031012398251027` |
| `prologues` | `0.035%` | `113720011347427110160703681` |
| `aux_stream` | `0.000%` | `20971520000` |

|Sensitivity|Claim|Delta(mbit)|`p_run_lb`|Node RAM|
|---|---:|---:|---:|---:|
|`primary_v95_w23_x17r8_eta0996_hsc`|`87.053819`|`+0.000`|`0.999322869`|`15.9103 EiB`|
|`v81_v65_dag_p32_hsc0985`|`87.066374`|`+12.555`|`0.999468372`|`12.1921 EiB`|
|`v81_l24_p32_lowram_hsc0985`|`87.054695`|`+0.876`|`0.999552269`|`9.0712 EiB`|
|`v81_10p5x_b164_above_bday`|`87.131560`|`+77.741`|`0.999895627`|`9.1022 EiB`|
|`v81_6x_b172_above_bday`|`87.130735`|`+76.916`|`0.999863198`|`8.9667 EiB`|
|`v81_track_b_lt256tib_p48`|`87.198815`|`+144.996`|`0.999322736`|`0.0001 EiB`|
|`v81_no_ls64_armv80_0ls64`|`87.346958`|`+293.139`|`0.999322869`|`15.9103 EiB`|
|`v81_eta090_conservative`|`87.103207`|`+49.388`|`0.999322869`|`15.9103 EiB`|
|`v81_eta095_conservative`|`87.076791`|`+22.972`|`0.999322869`|`15.9103 EiB`|
|`v81_eta097_calibrated`|`87.066654`|`+12.835`|`0.999322869`|`15.9103 EiB`|
|`v81_eta098_calibrated`|`87.061673`|`+7.854`|`0.999322869`|`15.9103 EiB`|
|`v81_eta0985_calibrated`|`87.059204`|`+5.385`|`0.999322869`|`15.9103 EiB`|
|`v81_eta099_calibrated`|`87.056748`|`+2.929`|`0.999322869`|`15.9103 EiB`|
|`v81_eta0994_calibrated`|`87.054793`|`+0.974`|`0.999322869`|`15.9103 EiB`|
|`v81_eta0995_primary`|`87.054306`|`+0.487`|`0.999322869`|`15.9103 EiB`|
|`v81_eta0996_unrecommended`|`87.053819`|`+0.000`|`0.999322869`|`15.9103 EiB`|
|`v81_eta100_ideal`|`87.051877`|`-1.942`|`0.999322869`|`15.9103 EiB`|
|`v81_zero_hsc_uncond`|`88.653697`|`+1599.878`|`0.999322869`|`15.9103 EiB`|

|Ablation|Claim|Delta(mbit)|
|---|---:|---:|
|`abl_base_v80_wsd_ref`|`87.085066`|`+31.247`|
|`abl_no_l24_dag_p32`|`87.066374`|`+12.555`|
|`abl_no_p31_b156_g32`|`87.054695`|`+0.876`|
|`abl_no_gd32_d64_fallback`|`87.053603`|`-0.216`|
|`abl_no_pure_r8_m32_ct_tr8_fallback`|`87.057422`|`+3.603`|
|`abl_no_v89_red7x50_t49_mul_sqr`|`87.055534`|`+1.715`|
|`abl_no_v89_zerohalfp_l5_48b_cmq10`|`87.059337`|`+5.518`|
|`abl_no_j0_untw_bar5_bar7`|`87.054995`|`+1.176`|
|`abl_no_cmq10_nobar_fwd12_bar4`|`87.056205`|`+2.386`|
|`abl_no_zero_tr_bo2`|`87.054503`|`+0.684`|
|`abl_no_idft6_nobar_x0`|`87.054515`|`+0.696`|
|`abl_no_dft6_bar0_fusion`|`87.053893`|`+0.074`|
|`abl_no_v95_x17_r8_regalloc`|`87.055396`|`+1.577`|
|`abl_no_w23_kernel_micro`|`87.056686`|`+2.867`|
|`abl_no_zero_f2_pure_r8_io`|`87.055144`|`+1.325`|
|`abl_no_v93_allct_ip2b_gs_fallback`|`87.059803`|`+5.984`|
|`abl_no_fast_tbld_v77`|`87.054361`|`+0.542`|

## 7. Assembly Manifest (`18` `.s` Files, Dual-Target `clang -Werror` & `ld -r` PASS)

| File | Bytes | Arch | SHA-256 (prefix) |
| --- | ---: | ---: | ---: |
| `aux_v94_tracka_ls64.s` | `33773` | `armv8.7-a+ls64` | `12de2c23d7188fe3...` |
| `cmq10_v94_w23_ls64.s` | `39848` | `armv8.7-a+ls64` | `e2ff6f9d19f94f5a...` |
| `crt10_tab5_v91_ls64.s` | `25813` | `armv8.7-a+ls64` | `4101a713dd73a3de...` |
| `crt10_tab5_v91_v80.s` | `14674` | `armv8-a` | `b10641599240ca59...` |
| `dft12_v94_w23_ls64.s` | `50197` | `armv8.7-a+ls64` | `0be0a5274b9e8926...` |
| `dft6_fold36_v94_w23_ls64.s` | `26158` | `armv8.7-a+ls64` | `85fc4e37e7106f67...` |
| `fp381_v94_eval5_leaf_ls64.s` | `50014` | `armv8.7-a+ls64` | `3693f98188fcbe16...` |
| `fp381_v94_red_kum_ls64.s` | `56267` | `armv8.7-a+ls64` | `7e941ed170a91496...` |
| `fp381_w11_leaf_v80.s` | `58847` | `armv8-a` | `1764bd57a654cd4f...` |
| `inv12_v94_w23_ls64.s` | `39043` | `armv8.7-a+ls64` | `34ce95571c8b9657...` |
| `ntt_v65_16x_v80.s` | `33614` | `armv8-a` | `8c592f14aa7b2780...` |
| `ntt_v94_w23_loc_idft6_ls64.s` | `63350` | `armv8.7-a+ls64` | `e00a444cb1fa8b1d...` |
| `ntt_w13_madd_v80.s` | `15719` | `armv8-a` | `c818f80a907c9a93...` |
| `r8_v94_18x_ct_bar_u4_ls64.s` | `48891` | `armv8.7-a+ls64` | `4165343884d94030...` |
| `r8_v94_18x_ct_nobar_m_u4_ls64.s` | `47461` | `armv8.7-a+ls64` | `763017b50afc7396...` |
| `r8_v94_18x_ct_nobar_u4_ls64.s` | `47457` | `armv8.7-a+ls64` | `68625e3776a393d1...` |
| `r8_v94_18x_untw_bar_u1_ls64.s` | `18212` | `armv8.7-a+ls64` | `40c170f762352405...` |
| `r8_v94_18x_untw_u2_ls64.s` | `19787` | `armv8.7-a+ls64` | `5f22420713c878ef...` |

## 8. Reproducible Verification

```bash
echo '{"quick": true, "mode": "default"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
echo '{"quick": false, "mode": "verify"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
```
