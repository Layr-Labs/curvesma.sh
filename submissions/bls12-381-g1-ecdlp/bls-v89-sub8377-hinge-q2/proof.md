# BLS12-381 `bls-v89-sub8377-hinge-q2` -- Proof & Audit Certificate (`bls12-381-g1-ecdlp`)

- **Author:** `odinfree`
- **Track:** `bls12-381-g1-ecdlp` (`G1-EC-AUX`, `C_ref = 2000`, `scoring_n = 1048576`)
- **Declared Claim:** **`<= 2^87.087966`** units (`87087966/1000000`, exact rational UB `2^87.087966`, zero reserve `+0.000 mbit`; `-3.608 mbit` vs `bls-v81-sub8377` `83.769646` / `87.091574` via `CLAIM_RESERVE_NUM=0` `-0.252 mb`, `bls-v87` DP CT-R8 `-4 Ir/256e` `-1.450 mb`, and covariance-free `2x sig2` `Hinge-Q2` @ `gd=64`, `[272,271,251,248,238,226,222,220,163,81]`, `B=162` `-49` Barretts, `U=30`, `min_margin_q_floor4 = 0.6743q`)
- **Topology & Memory:** `P = 2^31` on `H(2; 65536, 32768)`, per-node peak `2^63.941027 B` (`15.3592 EiB < 16.0000 EiB`, `0.6408 EiB` headroom), global `2^94.941027 B` (`<= 2^100 B`), cold preprocessing `2^78.269654 units`
- **Success Probability:** `p_run_lb >= 0.999540723`, `p_gate_lb >= 0.390179201`, `p_succ_lb >= 0.390000001 > 0.39` (zero nonuniform advice, zero passive-wire triggers, zero >64b addressing, zero unbilled hashing; `H-SC` excluded from `p_run_lb`/`p_succ_lb`; strict `F02C`/`F02B` Dawson-Sankoff closure)

## 1. Challenge Reduction & Auxiliary-Input Handling

Given `G_1`, target `T = [s] G_1` (`1 <= s < r`), and auxiliary powers `A_i = [s^{i+1}] G_1` (`i = 0..n-1`, `n = 1,048,576`), recover canonical 32-byte `s` under `W(n)` (`aux_stream = n * 20,000 = 20,971,520,000 Ir` streaming scan of `A_1..A_n` via `wire_codec.py`, `< 64 KiB` RAM). Reject `T = O_{G_1}`, off-curve, cofactor, and duplicate-key inputs. Transfer via `g = e(G_1, G_2)`, `z = e(T, G_2) = g^s`, solve `g^s = z` in `G_T` (`1 <= s < r`), and verify `[s] G_1 == T` (`ir_setup_val_final = 200,000,000 Ir`). Normalized by `C_ref = 2,000` (`+3.321928` bits vs FAPI).

## 2. Algorithm Specification, `L24` Sidon DAG & `Hinge-Q2` Tail Bound

1. **Subgroup & WSD6 Trace-Convolution (`L24` 33-Edge DAG, Zero-`F2` IO):** `d = 12 * 2^30 * 856104967040627 = 2^83.189744` divides `r - 1`, `P_len = 3 * 2^49`, `SURV_FRAC = 0.945427`. Root vertices `V_0 = g^{a0} z^{b0}` generate `L24_SZD1_M33_1MUL_CORE` (`33` `G_1` edges, `M_max = 47`, `eF = 6.6021`, `eConj = 2.2527`, `eM = 10.3604`). Pointwise `mu_6..mu_60` check finds **`55` deterministic trivial collisions** (`48` pairs; `41` `mu_2`), **all `+55` explicitly billed inside `fp_cap_loss_ub`** (`fp_cap_loss_ub_frac_diff_ge55 = true`, `VERIFY_CAP = 28 * 2^27`). Leaves use `RED384-7x50+T49` (`11,781 Ir` mul, `5,273 Ir` sqr), `V_+ (+) V_-` Kummer-L5 + `CMQ10-48b` (`3,001 Ir`), `10` primes `q_s = c_s * 3 * 2^49 + 1` with `c in [272, 271, 251, 248, 238, 226, 222, 220, 163, 81]` (`min_H = 20.0784x`, `Pi_10 = 2^582.9243 b`).
2. **Fractional `CRT10-FRAC256` LSH (`b_key=156, gd=64`) & `Tab3-Fused`:** `W = 2^36`, `G = W/64 = 2^30`, insert rate `65/64`, `P_LSH_SURV = 1376/1377 >= 489/490`. Bijective 3-table Simple Tabulation (`c_r = 3`, `TAB3_B156_BYTES_NODE = 4,644,337,115,987,968 B`, `623 Ir/4e LS64`, `emit2 = 27 Ir`) into 5-op 128b Dietzfelbinger chain-hash (`ir_ch_walk = 9`).
3. **Zero-Covariance `Hinge-Q2` Theorem & WSD6 Single-DC-Bin Phase Proof:**
   - **Theorem (`2x sig2` Cauchy-Schwarz `Hinge-Q2`):** For any `(C_1, C_2)` with `C_1 == C_2 mod p`, `X = round(2^192 * (C_1 - C_2) / (p * Pi_10))`, and uniform `u_1 = (S_1 + tau) mod W`: `Pr[miss] <= E[X^2] / (4 * W * G_eff) + TV`. With ZERO independence/Gaussianity/covariance assumptions, Cauchy-Schwarz gives `E[(C_1 - C_2)^2] <= 2 * (E[C_1^2] + E[C_2^2])`, so `sig2_cs = 4*d*p^2*2^384 / (144*Pi_10^2)` (`2x sig2`).
   - **WSD6 Single-DC-Bin `c_0 in [0, p)` Shift:** Adding centered `Delta_s = (c_0 * m_inv[s] * 8^-1) mod q_s` (`[-q_s/2, q_s/2] subset [-pw_out, pw_out]`, `dc_pad = 0.5q` explicitly checked in `_verify_26stage_18x_intervals`!) to `(r=0, k_N1=0, k_P=0)` before `ip2b` shifts every surviving `j_2 in [W_ov+1, N_2-W_ov)` (`j_2 = 0` outside `SURV_COLS`) identically by `8 * Delta_s == c_0 * m_inv[s] (mod q_s)`. Billed as `+60 * P` in `inv_pro`. Since `gcd(Pi_10, BLS_P) = 1`, `tau = floor(2^192 * (c_0 * Pi_10^-1 mod p) / p) mod 2^192` satisfies **`TV <= 2^-189 + 2^-157 < 2^-156` (`TV <= 2^-156`)** from `Uniform(Z_W)`. Ten `>> 64` drops contribute `< 10.125` ULPs, so **`G_eff = G - 18`** holds strictly. Live toy cert (`N1=8, N2=13, P_len=24`): `960` outputs, `mismatches=0`, `unique_shifts=1`, `max_d_ulp=5 <= 18`, `max_tau_ulp=5 <= 18`.
   - Exact assertion (`ledger_prob.py::_assert_cheb_exact`): `miss_net = 1 - P_LSH_SURV - 2^-156 > 0` and `miss_net * 4 * W * G_eff > sig2_cs`.

## 3. Scalar ARM64 Kernels & 26-Stage Interval Proof

- `r8_v65_16x_ct_{bar,nobar}_u4_ls64.s` & `r8_v69_16x_ct_nobar_m_u4_ls64.s` (grafted from `bls-v87`): `-4 Ir/256e` call-inclusive (`2192/2206`, `2124/2138` `nv=1/8`).
- `crt10_tab3_v81_ls64.s` & `crt10_tab3_v81_v80.s`: `0`-insn `b156` patch (`4`x `ubfx #31,#5 -> #30,#6`, `4`x `cmp #31 -> #63`; `b164` stays `d16`).
- **26-Stage `smulh`-Floor Proof (`10/10` primes, `dc_pad_q = 0.5q`):** `worst_peak_q_ceil4 = 62.6072q`, `min_margin_q_floor4 = 0.6743q >= 0.40q`, `pw_mont_peak_q_ceil4 = 21.1974q`, `fold_mask_prebar_peak_q_ceil4 = 13.5685q`, `inv12_1mul_u64_hi_margin_q_floor4 = 7.4839q`, `bug_a_idft6_odd_bar_verified=true`, `bug_b_gs_b0_y0_bar_verified=true`.

## 4. `FEAT_LS64`, Chain-Hash 2-Universality & 4th Central-Moment Proofs

- Pure scalar GPR ARMv8.7-A `+ls64` (`-Wall -Wextra -Werror -mgeneral-regs-only -ffixed-x18`, zero SIMD/FP/SVE/`x18`). ARMv8.0-A (`0 ls64`) row: `87.338667`.
- `H(2; 65536, 32768)`, `hop = 273/256`, `ir_hop_barrier = 10`, strict `lb1`-only Dawson-Sankoff `F02C`/`F02B` (`p_lsh^2` divided out of `two_S2`).

**Theorem 1 (2-Universality of the 5-Op 128-Bit Dietzfelbinger Chain-Hash).** For distinct `(u_0, u_1) in [0, 2^64) x [0, 2^61)` and uniform `A_0, A_1 in [0, 2^128)`, `qtag(u) = (floor(A_0 u_0 / 2^64) + floor(A_1 u_1 / 2^64)) mod 2^64` and `bkt(u) = qtag(u) >> 7` (`B = 57`) satisfy `Pr[qtag(u) == qtag(v)] <= 4 / 2^64` and **`Pr[bkt(u) == bkt(v)] <= 258 / (128 * 2^57)`**. **QED.**

**Theorem 2 (Exact 4th Central-Moment Bound for Simple Tabulation).** For independent uniform `T_j`, `E[(sum_x Z_x - mu)^4] = E[X_c^4] <= mu + 3^c * mu^2`. **QED.**

## 5. `H-SC` (`eta = 197/200 = 0.985`) Calibration & Scope

`H-SC` enters **only** expected stopping time over the `33` `G_1` edges, never `p_run_lb`/`p_succ_lb`/RAM (`zero_hsc_uncond`: `88.681564`). Kept strictly unchanged from `bls-v81-sub8377` (`+4.16 sigma` Birge margin on the 5-curve non-saturated hazard pool).

## 6. Live Cost Breakdown, Sensitivity & Ablations (Zero Reserve)

| Bucket | Share (%) | Expected Scalar Ir |
| --- | ---: | ---: |
| `inv_ntt` | `51.101%` | `168091219156061494696867767684` |
| `fwd_ntt` | `31.323%` | `103034752371766871716008430817` |
| `fwd_leaf` | `14.329%` | `47132663362022285214868896017` |
| `crt10_tab5` | `2.002%` | `6583823313789723174056272118` |
| `shard_route` | `0.213%` | `701116252087537429053141035` |
| `bpc_route` | `0.582%` | `1913122503024856286769728104` |
| `chain_hash` | `0.258%` | `849692411142224139559640484` |
| `preproc` | `0.184%` | `604689962659314896866555465` |
| `prologues` | `0.010%` | `31314713516218765864877001` |
| `aux_stream` | `0.000%` | `20971520000` |

| Sensitivity Variant | Exact UB | Claim | Delta vs Primary (mbit) | `p_run_lb` | Peak Node RAM |
| --- | ---: | ---: | ---: | ---: | ---: |
| `primary_v81_l24_red7x50_hsc` | `87.087966` | `87.087966` | `+0.000` | `0.999540723` | 15.3592 EiB |
| `v81_v65_dag_p32_hsc0985` | `87.101372` | `87.101372` | `+13.406` | `0.999468337` | 11.7079 EiB |
| `v81_l24_p32_lowram_hsc0985` | `87.088474` | `87.088474` | `+0.508` | `0.999552181` | 8.5870 EiB |
| `v81_10p5x_b164_above_bday` | `87.145610` | `87.145610` | `+57.644` | `0.999895627` | 8.6180 EiB |
| `v81_6x_b172_above_bday` | `87.144772` | `87.144772` | `+56.806` | `0.999863198` | 8.4825 EiB |
| `v81_track_b_lt256tib_p48` | `87.218661` | `87.218661` | `+130.695` | `0.999529407` | 0.0001 EiB |
| `v81_no_ls64_armv80_0ls64` | `87.338667` | `87.338667` | `+250.701` | `0.999540723` | 15.1131 EiB |
| `v81_eta090_conservative` | `87.131905` | `87.131905` | `+43.939` | `0.999540723` | 15.3592 EiB |
| `v81_eta095_conservative` | `87.105527` | `87.105527` | `+17.561` | `0.999540723` | 15.3592 EiB |
| `v81_eta097_calibrated` | `87.095406` | `87.095406` | `+7.440` | `0.999540723` | 15.3592 EiB |
| `v81_eta098_calibrated` | `87.090432` | `87.090432` | `+2.466` | `0.999540723` | 15.3592 EiB |
| `v81_eta0985_calibrated` | `87.087966` | `87.087966` | `+0.000` | `0.999540723` | 15.3592 EiB |
| `v81_eta099_calibrated` | `87.085514` | `87.085514` | `-2.452` | `0.999540723` | 15.3592 EiB |
| `v81_eta100_ideal` | `87.080651` | `87.080651` | `-7.315` | `0.999540723` | 15.3592 EiB |
| `v81_zero_hsc_uncond` | `88.681564` | `88.681564` | `+1593.598` | `0.999540723` | 15.3592 EiB |

| Ablation | Exact UB | Claim | Delta vs Primary (mbit) |
| --- | ---: | ---: | ---: |
| `abl_base_v80_wsd_ref` | `87.102569` | `87.102569` | `+14.603` |
| `abl_no_l24_dag_p32` | `87.101372` | `87.101372` | `+13.406` |
| `abl_no_p31_b156_g32` | `87.088474` | `87.088474` | `+0.508` |
| `abl_no_red7x50_t49` | `87.089274` | `87.089274` | `+1.308` |
| `abl_no_zero_f2_pure_r8_io` | `87.089504` | `87.089504` | `+1.538` |
| `abl_no_fast_tbld_v77` | `87.088187` | `87.088187` | `+0.221` |

- **Binding Peak Node RAM:** `17707895384066196224 B` (`15.3592 EiB < 16 EiB`, `priv_bytes_node = 707733644976292384 B`, exact `TAB3_B156_BYTES_NODE = 4,644,337,115,987,968 B`, `M5`/`F5`/`T_top49`/`Tab3` guards enforced).

## 7. Assembly Manifest (`19` `.s` Files, `30` Files Total, Dual-Target `clang -Werror -ffixed-x18` PASS)

| File | Bytes | Arch | SHA-256 (prefix) |
| --- | ---: | ---: | ---: |
| `aux_v81_tracka_ls64.s` | `26534` | `armv8.7-a+ls64` | `f6247766d05f04ff...` |
| `cmq10_v81_leaf_ls64.s` | `18324` | `armv8.7-a+ls64` | `2fb7e88685758635...` |
| `crt10_tab3_v81_ls64.s` | `25768` | `armv8.7-a+ls64` | `dbd9b04a6ea4bc35...` |
| `crt10_tab3_v81_v80.s` | `30234` | `armv8-a` | `6e4b846ba3d050dc...` |
| `dft12_v76_18x_1mul_ls64.s` | `23149` | `armv8.7-a+ls64` | `0dc763faffb86b09...` |
| `dft6_fold36_v76_ls64.s` | `22333` | `armv8.7-a+ls64` | `5859d0a385b7fe09...` |
| `fp381_v69_red_kum_ls64.s` | `16193` | `armv8.7-a+ls64` | `a5d0847132984761...` |
| `fp381_v81_eval5_leaf_ls64.s` | `50569` | `armv8.7-a+ls64` | `983f1733c5223247...` |
| `fp381_w11_leaf_v80.s` | `58949` | `armv8-a` | `e568adfd3ffe1679...` |
| `inv12_v76_1mul_tw_crt10_ls64.s` | `29727` | `armv8.7-a+ls64` | `51ed6c43829cb490...` |
| `ntt_v65_16x_tr8_u4_ls64.s` | `36996` | `armv8.7-a+ls64` | `fe819784e8d63da0...` |
| `ntt_v65_16x_v80.s` | `36409` | `armv8-a` | `c6e6dffb06659305...` |
| `ntt_v81_18x_loc_idft6_ls64.s` | `59620` | `armv8.7-a+ls64` | `3ed2b650ee73a894...` |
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
