# BLS12-381 `bls-v88-hinge-q2-eta0994` -- Proof & Audit Certificate (`bls12-381-g1-ecdlp`)

- **Author:** `odinfree`
- **Track:** `bls12-381-g1-ecdlp` (`G1-EC-AUX`, `C_ref = 2000`, `scoring_n = 1048576`)
- **Declared Claim:** **`<= 2^87.096919`** units (`87096919/1000000`, exact rational UB `2^87.096919`, zero reserve `+0.000 mbit`; `-1.378 mbit` vs `bls-v87-wsd-ntt-hsc-eta0994` via unconditional covariance-free `2x sig2` Hinge-Q2 bound at `gd=32`, zero-insn `crt10_tab5` mask shift, exhaustive `C(22,10)` global opt `[272,271,251,248,238,226,222,220,163,100]`, `B=164`, `U=30`, `min_margin_q_floor4 = 0.4540q`)
- **Topology & Memory:** `P = 2^32` on `H(2; 65536, 65536)`, per-node peak `2^63.505269 B` (`11.3551 EiB < 16.0000 EiB`, `4.6449 EiB` headroom), global `2^95.505269 B` (`<= 2^100 B`), cold preprocessing `2^78.838351 units`
- **Success Probability:** `p_run_lb >= 0.999496277`, `p_gate_lb >= 0.390196551`, `p_succ_lb >= 0.390000001 > 0.39` (zero nonuniform advice, zero passive-wire triggers, zero >64b addressing, zero unbilled hashing; `H-SC` excluded from `p_run_lb`/`p_succ_lb`; strict `F02C`/`F02B` Dawson-Sankoff closure)

## 1. Challenge Reduction & Auxiliary-Input Handling

Given `G_1`, target `T = [s] G_1` (`1 <= s < r`), and auxiliary powers `A_i = [s^{i+1}] G_1` (`i = 0..n-1`, `n = 1,048,576`), recover canonical 32-byte `s` under `W(n)` (`aux_stream = n * 20,000 = 20,971,520,000 Ir` streaming scan via `wire_codec.py`, `< 64 KiB` RAM). Reject `T = O_{G_1}`, off-curve, cofactor, and duplicate-key inputs. Transfer via `g = e(G_1, G_2)`, `z = e(T, G_2) = g^s`, solve `g^s = z` in `G_T` (`1 <= s < r`), and verify `[s] G_1 == T` (`ir_setup_val_final = 200,000,000 Ir`). Normalized by `C_ref = 2,000` (`+3.321928` bits vs FAPI).

## 2. Algorithm Specification & `Hinge-Q2` Unconditional Tail Bound

1. **Subgroup & Partial-Wrap WSD6 Trace-Convolution:** `d = 12 * 2^30 * 856104967040627 = 2^83.189744` divides `r - 1`, `P_len = 3 * 2^49`, `SURV_FRAC = 0.945427`. Each DAG vertex `V_i = g^{a_i} z^{b_i}` uses distributed radix-16 combs, local `1,152 B` windows, `Fp12_eval5x3 + RED384` (`11,877 Ir`), weakly self-dual 6-mul 3-table `V_+ (+) V_-` Kummer-L5 + `CMQ10-48b` (`3,065 Ir`), and `10` deterministic NTT primes `q_s = c_s * 3 * 2^49 + 1` with `c in [272, 271, 251, 248, 238, 226, 222, 220, 163, 100]` (`min_H = 20.0784x`, `Pi_10 = 2^583.2283 b`).
2. **Fractional `CRT10-FRAC256` LSH (`gd=32`) & `Tab3-Fused`:** `b_lsh = 157 b`, `W = 2^35`, `G = W/32 = 2^30`, insert rate `33/32`, `P_LSH_SURV = 1048/1049 >= 489/490`. Bijective 3-table simple tabulation `c_r = 3` (`TAB3_B157_BYTES_NODE = 4,785,074,605,129,728 B`, `622 Ir/4e LS64`, `emit2 = 27 Ir`), scattered across `H(2; 65536, 65536)` into 2-word Dietzfelbinger chain-hash (`12.5 Ir/rec`, `ir_ch_walk = 14`).
3. **Zero-Covariance `Hinge-Q2` Theorem & WSD6 Single-DC-Bin Phase Proof:**
   - **Theorem (`2x sig2` Cauchy-Schwarz `Hinge-Q2`):** For any `(C_1, C_2)` with `C_1 == C_2 mod p`, set `X = round(2^192 * (C_1 - C_2) / (p * Pi_10))` and let `u_1 = (S_1 + tau) mod W` be uniform in `Z_W`. For any `d_a in Z`, `Pr[miss | d_a] = 0` for `|d_a| <= G`, `(|d_a| - G)/W` for `G < |d_a| <= W + G`, and `<= 1 < (|d_a| - G)/W` for `|d_a| > W + G`. By `(z - G_eff)_+ <= z^2 / (4 * G_eff)`, `Pr[miss] <= E[X^2] / (4 * W * G_eff) + TV`. With ZERO independence/Gaussianity/covariance assumptions, Cauchy-Schwarz gives `E[(C_1 - C_2)^2] <= 2 * (E[C_1^2] + E[C_2^2])`, so `sig2_cs = 4*d*p^2*2^384 / (144*Pi_10^2)` (`2x sig2`).
   - **WSD6 Single-DC-Bin Run-Random Phase `c_0 in [0, p)`:** Adding `Delta_s = (c_0 * m_inv[s] * 8^-1) mod q_s` (centered to `[-q_s/2, q_s/2] subset [-pw_out, pw_out]`) to the single DC bin `(r=0, k_N1=0, k_P=0)` before `ip2b` shifts every surviving column `j_2 in [W_ov+1, N_2-W_ov)` (`j_2 = 0` excluded since `W_ov > 0`) identically by `8 * Delta_s == c_0 * m_inv[s] (mod q_s)` (`2` from `idft6`, `2` from `fold_mask`, `2` from `inv12`). Billed explicitly as `60 Ir` per tile per prime (`600 * P` in `inv_pro`). Since `gcd(Pi_10, BLS_P) = 1`, `z_0 = c_0 * Pi_10^-1 mod p` is uniform on `Z_p`, so `tau = floor(2^192 * z_0 / p) mod 2^192` satisfies **`TV <= 2^-189 + 2^-157 < 2^-156` (`TV <= 2^-156`)** from `Uniform(Z_W)`. Each of 10 `>> 64` drops `< 1` ULP (`eps_i in [0, 10.125)`), so **`G_eff = G - 18`** is strictly valid with `> 6.75` ULPs margin. Live toy cert (`N1=8, N2=13, P_len=24`): `960` outputs, `mismatches=0`, `unique_shifts=1`, `max_d_ulp=5 <= 18`, `max_tau_ulp=4 <= 18`.
   - Exact assertion (`ledger_prob.py::_assert_hinge_q2_exact`): `miss_net = 1 - P_LSH_SURV - 2^-156 > 0` and `miss_net * 4 * W * G_eff > sig2_cs`. (`V_0 = g^{a0} z^{b0}`, `42` `G_1` edges, `0` `mu_2`/`mu_24` direct+inverse trivial collisions, `M_max = 56`, `eF = 6.7650`, `eConj = 1.7847`, `eM = 10.2021`.)
4. **BSGS & Gating:** `VERIFY_CAP = 2^31`, `2^40`-step BSGS billed in `preproc`, `K_gate = 0x63e3ebd58d4b8e9e315e540b3900d7b4`.

## 3. Scalar ARM64 Kernels & 26-Stage Interval Proof

- `crt10_tab5_v76_ls64.s` & `crt10_tab5_v76_v80.s`: `0`-insn patch on `b157` guard (`4`x `ubfx #31,#4 -> #30,#5`, `4`x `cmp #15 -> #31`; `b164` stays `d16`).
- All-CT 3D Inverse NTT + palindromic `idft6` (`327 Ir/48e`), `fp6_eval5` (`11,877 Ir`), `V_+ (+) V_-` Kummer-L5 (`3,065 Ir`), DP-optimal CT-R8 (`-4 Ir/256e`, `B=164`, `-28` vs `bls-v87`, `U=30` preserved).
- **26-Stage `smulh`-Floor Proof (`10/10` primes):** `worst_peak_q_ceil4 = 49.2318q`, `min_margin_q_floor4 = 0.4540q >= 0.40q`, `pw_mont_peak_q_ceil4 = 26.2894q`, `fold_mask_prebar_peak_q_ceil4 = 13.5685q`, `inv12_1mul_u64_hi_margin_q_floor4 = 7.4839q`, `bug_a_idft6_odd_bar_verified=true`, `bug_b_gs_b0_y0_bar_verified=true`.

## 4. `FEAT_LS64`, Hop Model & 4th Central-Moment Overflow Proof

- Pure scalar GPR ARMv8.7-A `+ls64` (`-mgeneral-regs-only -ffixed-x18`, zero SIMD/FP/SVE/`x18`). ARMv8.0-A (`0 ls64`) row: `87.345802`.
- `H(2; 65536, 65536)`, `hop = 273/256`, `ir_hop_barrier = 10` (`60,000 * 2 * P`), strict `lb1`-only Dawson-Sankoff `F02C`/`F02B` (`p_lsh^2` divided out of `two_S2`, zero LSH-pair independence needed!).

**Theorem (Exact 4th Central-Moment Bound for Simple Tabulation).** For independent uniform `T_j` (`h(x) = XOR_j T_j[x_j]`) and distinct keys with `q_x = |S_x|/2^w`, `mu = sum_x q_x`, `Z_x = 1[y ^ h(x) in S_x]`: `E[(sum_x Z_x - mu)^4] = E[X_c^4] <= mu + 3^c * mu^2`. **QED.**

## 5. `H-SC` (`eta = 497/500 = 0.994`) Calibration & Scope

`H-SC` enters **only** expected stopping time over the `42` `G_1` edges, never `p_run_lb`/`p_succ_lb`/RAM (`zero_hsc_uncond`: `88.923121`). Calibrated on `4,129,222` unmasked real prime BLS12 trials (`17` datasets, `d = 60..10,080`, WLS `eta(d) = (0.99869 +/- 0.00062) + (-2.499 +/- 0.155)/d`, Birge SE `0.00102`, `+4.60 sigma` margin at `0.994`; `V65 d=5040`: `0.99886 +/- 0.00103`, `d=10080`: `1.00144 +/- 0.00188`).

## 6. Live Cost Breakdown, Sensitivity & Ablations (Zero Reserve)

| Bucket | Share (%) | Expected Scalar Ir |
| --- | ---: | ---: |
| `inv_ntt` | `49.904%` | `165177099057228058545621369542` |
| `fwd_ntt` | `31.901%` | `105589664406445031696167448575` |
| `fwd_leaf` | `15.078%` | `49905081316442424548889663051` |
| `crt10_tab5` | `1.961%` | `6490649248299564804548502760` |
| `shard_route` | `0.210%` | `695704709054695507983037099` |
| `bpc_route` | `0.553%` | `1829668522177481424251054831` |
| `chain_hash` | `0.201%` | `665733408154603028941201049` |
| `preproc` | `0.183%` | `605872269739062941082372307` |
| `prologues` | `0.009%` | `30700128316059170942865146` |
| `aux_stream` | `0.000%` | `20971520000` |

| Sensitivity Variant | Exact UB | Claim | Delta vs Primary (mbit) | `p_run_lb` | Peak Node RAM |
| --- | ---: | ---: | ---: | ---: | ---: |
| `primary_v80_wsd6_allct_hsc` | `87.096919` | `87.096919` | `+0.000` | `0.999496277` | 11.3551 EiB |
| `v80_10p5x_b164_above_bday` | `87.157722` | `87.157722` | `+60.803` | `0.999955420` | 11.4928 EiB |
| `v80_6x_b172_above_bday` | `87.156991` | `87.156991` | `+60.072` | `0.999917395` | 11.2976 EiB |
| `v80_track_b_lt256tib_p48` | `87.229406` | `87.229406` | `+132.487` | `0.999500987` | 0.0002 EiB |
| `v80_no_ls64_armv80_0ls64` | `87.345802` | `87.345802` | `+248.883` | `0.999496277` | 11.3551 EiB |
| `v80_eta090_conservative` | `87.144508` | `87.144508` | `+47.589` | `0.999496277` | 11.3551 EiB |
| `v80_eta095_conservative` | `87.118548` | `87.118548` | `+21.629` | `0.999496277` | 11.3551 EiB |
| `v80_eta097_calibrated` | `87.108583` | `87.108583` | `+11.664` | `0.999496277` | 11.3551 EiB |
| `v80_eta098_calibrated` | `87.103685` | `87.103685` | `+6.766` | `0.999496277` | 11.3551 EiB |
| `v80_eta0985_calibrated` | `87.101256` | `87.101256` | `+4.337` | `0.999496277` | 11.3551 EiB |
| `v80_eta099_calibrated` | `87.098842` | `87.098842` | `+1.923` | `0.999496277` | 11.3551 EiB |
| `v80_eta0994_calibrated` | `87.096919` | `87.096919` | `+0.000` | `0.999496277` | 11.3551 EiB |
| `v80_eta100_ideal` | `87.094052` | `87.094052` | `-2.867` | `0.999496277` | 11.3551 EiB |
| `v80_zero_hsc_uncond` | `88.923121` | `88.923121` | `+1826.202` | `0.999496277` | 11.3551 EiB |

| Ablation | Exact UB | Claim | Delta vs Primary (mbit) |
| --- | ---: | ---: | ---: |
| `abl_full_v76_baseline` | `87.151017` | `87.151017` | `+54.098` |
| `abl_v78_wsd_parent` | `87.117704` | `87.117704` | `+20.785` |
| `abl_no_v79_allct_inv_untw_ip2b` | `87.110111` | `87.110111` | `+13.192` |
| `abl_no_v79_stride64_tr8_pw` | `87.104728` | `87.104728` | `+7.809` |
| `abl_no_v79_dft6_inv12_untw_fold` | `87.097657` | `87.097657` | `+0.738` |
| `abl_no_v78_kummer_wsd6_cmq10` | `87.113126` | `87.113126` | `+16.207` |
| `abl_no_v78_crt10_tab3_regpin` | `87.100246` | `87.100246` | `+3.327` |
| `abl_no_v78_eval5x3_chain_fuse` | `87.099015` | `87.099015` | `+2.096` |

- **Binding Peak Node RAM:** `13091539143642800208 B` (`11.3551 EiB < 16 EiB`, `priv_bytes_node = 424147605857452768 B`, exact `TAB3_B157_BYTES_NODE = 4,785,074,605,129,728 B`, `M5_drop_tab5_from_priv` guard enforced).

## 7. Assembly Manifest (`19` `.s` Files, `30` Files Total, Dual-Target `clang -Werror -ffixed-x18` PASS)

| File | Bytes | Arch | SHA-256 (prefix) |
| --- | ---: | ---: | ---: |
| `aux_v76_tracka_ls64.s` | `21599` | `armv8.7-a+ls64` | `795b3bc9722b3739...` |
| `cmq10_v69_leaf_ls64.s` | `18638` | `armv8.7-a+ls64` | `34b7be8b40b0df2b...` |
| `crt10_tab5_v76_ls64.s` | `25758` | `armv8.7-a+ls64` | `cb433e2c45271842...` |
| `crt10_tab5_v76_v80.s` | `30234` | `armv8-a` | `6bc4498c3ccc2857...` |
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
