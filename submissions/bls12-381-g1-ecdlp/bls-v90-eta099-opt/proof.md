# BLS12-381 `bls-v90-eta099-opt` -- Proof & Audit Certificate (`bls12-381-g1-ecdlp`)

- **Author:** `odinfree`
- **Track:** `bls12-381-g1-ecdlp` (`G1-EC-AUX`, `C_ref = 2000`, `scoring_n = 1048576`)
- **Declared Claim:** **`<= 2^87.084575`** units (`87084575/1000000`, exact UB `2^87.084575`, reserve `+0.000 mbit`; `-3.391 mbit` vs `bls-v89` `87.087966` via `HSC_ETA=99/100=0.990` `-2.452 mb`, DP `cs64` `-0.726 mb`, `VERIFY_CAP=18*2^27` `-0.213 mb`; `gd=64`, zero `.s` opcode edits)
- **Topology & Memory:** `P = 2^31` on `H(2; 65536, 32768)`, node peak `2^63.941027 B` (`15.3592 EiB < 16.0000 EiB`, `0.6408 EiB` free), global `2^94.941027 B` (`<= 2^100 B`), preproc `2^78.269654 units`
- **Success Probability:** `p_run_lb >= 0.999340185`, `p_gate_lb >= 0.390257498`, `p_succ_lb >= 0.390000001 > 0.39` (zero nonuniform advice, zero passive-wire, zero >64b addr; `H-SC` excluded from `p_run_lb`/`p_succ_lb`)

## 1. Challenge Reduction & Auxiliary-Input Handling

Given `G_1`, target `T = [s] G_1` (`1 <= s < r`), and auxiliary powers `A_i = [s^{i+1}] G_1` (`i = 0..n-1`, `n = 1,048,576`), recover canonical 32-byte `s` under `W(n)` (`aux_stream = n * 20,000 = 20,971,520,000 Ir` streaming scan of `A_1..A_n` via `wire_codec.py`, `< 64 KiB` RAM). Reject `T = O_{G_1}`, off-curve, cofactor, and duplicate-key inputs. Transfer via `g = e(G_1, G_2)`, `z = e(T, G_2) = g^s`, solve `g^s = z` in `G_T` (`1 <= s < r`), and verify `[s] G_1 == T` (`ir_setup_val_final = 200,000,000 Ir`). Normalized by `C_ref = 2,000` (`+3.321928` bits vs FAPI).

## 2. Algorithm Specification, `L24` Sidon DAG & `Hinge-Q2` Tail Bound

1. **WSD6 Trace-Convolution (`L24` 33-edge DAG, Zero-`F2` IO):** `d = 12 * 2^30 * 856104967040627 = 2^83.189744` divides `r - 1`, `P_len = 3 * 2^49`, `SURV_FRAC = 0.945427`. `V_0 = g^{a0} z^{b0}` drives `L24_SZD1_M33_1MUL_CORE` (`33` `G_1` edges, `M_max = 47`, `eF = 6.5948`, `eConj = 2.2465`, `eM = 10.3363`). Pointwise `mu_6..mu_60` finds **`55` deterministic trivial collisions** (`48` pairs; `41` `mu_2`), **all `+55` billed inside `fp_cap_loss_ub`** (`fp_cap_loss_ub_frac_diff_ge55 = true`, `VERIFY_CAP = 18 * 2^27 = 2,415,919,104`). Leaves use `RED384-7x50+T49` (`11,781 Ir` mul, `5,273 Ir` sqr), `V_+ (+) V_-` Kummer-L5 + `CMQ10-48b` (`3,001 Ir`), `10` primes `q_s = c_s * 3 * 2^49 + 1` with `c in [272, 271, 251, 248, 220, 187, 180, 177, 165, 163]` (`min_H = 20.0784x`, `Pi_10 = 2^582.9477 b`).
2. **`CRT10-FRAC256` LSH (`b_key=156, gd=64`) & `Tab3-Fused`:** `W = 2^36`, `G = W/64 = 2^30`, insert rate `65/64`, `P_LSH_SURV = 1376/1377 >= 489/490`, `TAB3_B156_BYTES_NODE = 4,644,337,115,987,968 B`, `623 Ir/4e LS64`, `emit2 = 27 Ir`, 5-op 128b Dietzfelbinger chain-hash (`ir_ch_walk = 9`).
3. **Zero-Covariance `Hinge-Q2` & WSD6 Single-DC-Bin Shift:** Cauchy-Schwarz yields `E[(C_1-C_2)^2] <= 2(E[C_1^2]+E[C_2^2])`, so `sig2_cs = 4*d*p^2*2^384 / (144*Pi_10^2)` (`2x sig2`, zero covariance assumption). Adding centered `Delta_s = (c_0 * m_inv[s] * 8^-1) mod q_s` (`dc_pad = 0.5q` checked in `_verify_26stage_18x_intervals`) to `(r=0, k_N1=0, k_P=0)` before `ip2b` shifts every surviving column identically (`+60 * P` in `inv_pro`). `TV <= 2^-156`, `G_eff = G - 18`. Toy cert: `mismatches=0`, `unique_shifts=1`, `max_d_ulp=5 <= 18`, `max_tau_ulp=4 <= 18`.

## 3. Scalar ARM64 Kernels & 26-Stage Interval Proof

- Unchanged `19` `.s` instruction streams from `bls-v89` (`r8_ct` `-4 Ir/256e`, `crt10_tab3` `b156`/`gd=64`, lossless comment/blank strip `-3,243 B`).
- **26-Stage `smulh`-Floor Proof (`10/10` primes, `B=143` = `116` stage `B` + `27` bottom `b`, `U=30`, `dc_pad_q = 0.5q`):** `worst_peak_q_ceil4 = 32.7759q`, `min_margin_q_floor4 = 0.4801q >= 0.40q`, `pw_mont_peak_q_ceil4 = 29.7998q`, `fold_mask_prebar_peak_q_ceil4 = 13.9325q`, `inv12_1mul_u64_hi_margin_q_floor4 = 6.4127q`, `bug_a_idft6_odd_bar_verified=true`, `bug_b_gs_b0_y0_bar_verified=true`.

## 4. `FEAT_LS64`, Chain-Hash 2-Universality & 4th Central-Moment Proofs

- Pure scalar GPR ARMv8.7-A `+ls64` (`-Wall -Wextra -Werror -mgeneral-regs-only -ffixed-x18`, zero SIMD/FP/SVE/`x18`). ARMv8.0-A (`0 ls64`): `87.338426`.
- `H(2; 65536, 32768)`, `hop = 273/256`, `ir_hop_barrier = 10`, strict `lb1`-only Dawson-Sankoff closure (`p_lsh^2` divided out of `two_S2`).
- **Theorem 1 (128b Dietzfelbinger 2-Universality):** `Pr[qtag(u)==qtag(v)] <= 4/2^64` and `Pr[bkt(u) == bkt(v)] <= 258 / (128 * 2^57)`. *Proof:* `x27 = (umulh(k0,a0_hi)+umulh(k1,a1_hi)+k0*a0_lo+k1*a1_lo) mod 2^64` on uniform 128b `(a0,a1)` (<=2 dropped low-64 carries); for `u!=v`, coset diff gives `<=3/2^64<=4/2^64` (`qtag`) and `<=258/(128*2^57)` (`bkt`). **QED.**
- **Theorem 2 (Simple Tabulation 4th Moment):** `E[(sum_x Z_x - mu)^4] = E[X_c^4] <= mu + 3^c * mu^2`. *Proof:* Induction on `c` (`TAB3_C_R=3` in `p_h1`/`p_fn`, `c+1=4` in `p_gs`/`p_hn`/`p_h0`); independence kills odd singletons and each extra char multiplies paired variance by <=3 (SplitMix64 fill is a pseudorandom surrogate). **QED.**

## 5. `H-SC` (`eta = 99/100 = 0.990`) 28-Run Calibration (`N = 3,703,244` Total, `14`-Run Hazard Pool `N = 1,277,952`)

`H-SC` enters **only** expected stopping time over the `33` `G_1` edges, never `p_run_lb`/`p_succ_lb`/RAM (`zero_hsc_uncond`: `88.680989`). Expanding `bls-v81`'s 5-curve hazard pool (`d^3/r in [0.0275, 0.0306]`, `N=360,448`, `eta=0.99422+/-0.00222` Birge) with 9 fresh-seed real-prime BLS12 curves (`d=1,440..16,740`, `N=917,504`, `55` exact `mu_6` collisions skipped, `m1==m` skipped, `deff=c1+c2+c3+shr`; `u=559 d=1440` reproduces `0.99205` within `0.015 sigma`):

| Tier | `u` | `d` | `nc` | `d^3/r` | `N` | `eta_MLE +/- SE` | `chi2/dof` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `orig` | `559` | `1440` | `67808377` | `0.0306` | `131072` | `0.99205+/-0.00275` | `0.915` |
| `orig` | `-836` | `2376` | `205578670` | `0.0275` | `65536` | `0.99042+/-0.00388` | `0.806` |
| `orig` | `1195` | `3900` | `522885634` | `0.0291` | `65536` | `0.99323+/-0.00389` | `1.387` |
| `orig` | `-1517` | `5412` | `978552986` | `0.0299` | `65536` | `1.00343+/-0.00393` | `1.430` |
| `orig` | `2500` | `10500` | `3720237500` | `0.0296` | `32768` | `0.99453+/-0.00550` | `1.457` |
| `new` | `559` | `1440` | `67808377` | `0.0306` | `262144` | `0.99210+/-0.00194` | `0.701` |
| `new` | `-836` | `2376` | `205578670` | `0.0275` | `131072` | `0.99516+/-0.00275` | `1.057` |
| `new` | `1195` | `3900` | `522885634` | `0.0291` | `131072` | `0.99096+/-0.00274` | `0.669` |
| `new` | `-1517` | `5412` | `978552986` | `0.0299` | `131072` | `0.99746+/-0.00276` | `1.015` |
| `new` | `2500` | `10500` | `3720237500` | `0.0296` | `65536` | `0.99534+/-0.00390` | `1.108` |
| `new` | `-2756` | `12084` | `4774260140` | `0.0306` | `65536` | `0.99635+/-0.00390` | `1.057` |
| `new` | `2881` | `12672` | `5436605455` | `0.0295` | `65536` | `0.99939+/-0.00391` | `1.072` |
| `new` | `-3515` | `16428` | `9292158050` | `0.0290` | `32768` | `1.00362+/-0.00555` | `1.261` |
| `new` | `3565` | `16740` | `9649007610` | `0.0290` | `32768` | `0.99671+/-0.00552` | `0.709` |

- **NEW-9 only (`k=9, N=917,504`):** `eta = 0.99475 +/- 0.00111` Birge (`+4.30 sigma` above `0.990`).
- **COMBINED hazard pool (`k=14, N=1,277,952`):** `eta = 0.99460 +/- 0.00099` Birge (`chi2/dof=1.251`, **`+4.67 sigma` above `0.990`**).
- **COMBINED `d >= 5,412` (`k=8, N=491,520`):** `eta = 0.99823 +/- 0.00143` Birge (`chi2/dof=0.596`, **`+5.77 sigma` above `0.990`**).
- **28-run `1/d` WLS (`N=3703244`):** `eta_inf = 0.99958 +/- 0.00082` Birge (`slope=-10.57`, `chi2/dof=1.657`, **`+11.73 sigma` above `0.990`**; hazard-14 `1/d` WLS `0.99793+/-0.00159`, `+4.98 sigma`).

## 6. Live Cost Breakdown, Sensitivity & Ablations (Zero Reserve)

| Bucket | Share (%) | Expected Scalar Ir |
| --- | ---: | ---: |
| `inv_ntt` | `51.088%` | `167655678133369941694256857933` |
| `fwd_ntt` | `31.342%` | `102855213553223895708520831900` |
| `fwd_leaf` | `14.356%` | `47111013793505334102355235934` |
| `crt10_tab5` | `2.002%` | `6569849791993879371668388332` |
| `shard_route` | `0.213%` | `699628201336016543893901034` |
| `bpc_route` | `0.582%` | `1909628432215193667663240343` |
| `chain_hash` | `0.258%` | `847466180725891583048163515` |
| `preproc` | `0.149%` | `490370557399397447568208922` |
| `prologues` | `0.010%` | `31263067810874972436976050` |
| `aux_stream` | `0.000%` | `20971520000` |

| Sensitivity Variant | Exact UB | Claim | Delta vs Primary (mbit) | `p_run_lb` | Peak Node RAM |
| --- | ---: | ---: | ---: | ---: | ---: |
| `primary_v81_l24_red7x50_hsc` | `87.084575` | `87.084575` | `+0.000` | `0.999340185` | 15.3592 EiB |
| `v81_v65_dag_p32_hsc0985` | `87.098229` | `87.098229` | `+13.654` | `0.999468337` | 11.7079 EiB |
| `v81_l24_p32_lowram_hsc0985` | `87.085298` | `87.085298` | `+0.723` | `0.999552181` | 8.5870 EiB |
| `v81_10p5x_b164_above_bday` | `87.145610` | `87.145610` | `+61.035` | `0.999895627` | 8.6180 EiB |
| `v81_6x_b172_above_bday` | `87.144772` | `87.144772` | `+60.197` | `0.999863198` | 8.4825 EiB |
| `v81_track_b_lt256tib_p48` | `87.218468` | `87.218468` | `+133.893` | `0.999322649` | 0.0001 EiB |
| `v81_no_ls64_armv80_0ls64` | `87.338426` | `87.338426` | `+253.851` | `0.999340185` | 15.1131 EiB |
| `v81_eta090_conservative` | `87.130983` | `87.130983` | `+46.408` | `0.999340185` | 15.3592 EiB |
| `v81_eta095_conservative` | `87.104595` | `87.104595` | `+20.020` | `0.999340185` | 15.3592 EiB |
| `v81_eta097_calibrated` | `87.094470` | `87.094470` | `+9.895` | `0.999340185` | 15.3592 EiB |
| `v81_eta098_calibrated` | `87.089495` | `87.089495` | `+4.920` | `0.999340185` | 15.3592 EiB |
| `v81_eta0985_calibrated` | `87.087028` | `87.087028` | `+2.453` | `0.999340185` | 15.3592 EiB |
| `v81_eta099_calibrated` | `87.084575` | `87.084575` | `+0.000` | `0.999340185` | 15.3592 EiB |
| `v81_eta100_ideal` | `87.079710` | `87.079710` | `-4.865` | `0.999340185` | 15.3592 EiB |
| `v81_zero_hsc_uncond` | `88.680989` | `88.680989` | `+1596.414` | `0.999340185` | 15.3592 EiB |

| Ablation | Exact UB | Claim | Delta vs Primary (mbit) |
| --- | ---: | ---: | ---: |
| `abl_base_v80_wsd_ref` | `87.099430` | `87.099430` | `+14.855` |
| `abl_no_l24_dag_p32` | `87.098229` | `87.098229` | `+13.654` |
| `abl_no_p31_b156_g32` | `87.085298` | `87.085298` | `+0.723` |
| `abl_no_red7x50_t49` | `87.085882` | `87.085882` | `+1.307` |
| `abl_no_zero_f2_pure_r8_io` | `87.086114` | `87.086114` | `+1.539` |
| `abl_no_fast_tbld_v77` | `87.084797` | `87.084797` | `+0.222` |

- **Binding Peak Node RAM:** `17707895384066196224 B` (`15.3592 EiB < 16 EiB`, `priv_bytes_node = 707733644976292384 B`, `TAB3_B156_BYTES_NODE = 4,644,337,115,987,968 B`).

## 7. Assembly Manifest (`19` `.s` Files, `30` Files Total, `954814 B`, Dual-Target `clang -Werror -ffixed-x18` PASS)

| File | Bytes | Arch | SHA-256 (prefix) |
| --- | ---: | ---: | ---: |
| `aux_v81_tracka_ls64.s` | `26392` | `armv8.7-a+ls64` | `ebbbff6b93e10c04...` |
| `cmq10_v81_leaf_ls64.s` | `18212` | `armv8.7-a+ls64` | `b53f928ef17a5e68...` |
| `crt10_tab3_v81_ls64.s` | `25631` | `armv8.7-a+ls64` | `8e9723b2f5c6828c...` |
| `crt10_tab3_v81_v80.s` | `30105` | `armv8-a` | `4958f832be1187c1...` |
| `dft12_v76_18x_1mul_ls64.s` | `22962` | `armv8.7-a+ls64` | `6ac38d7ef9036bfc...` |
| `dft6_fold36_v76_ls64.s` | `22121` | `armv8.7-a+ls64` | `764f247bac77e105...` |
| `fp381_v69_red_kum_ls64.s` | `16089` | `armv8.7-a+ls64` | `df01d305bfaf2c5d...` |
| `fp381_v81_eval5_leaf_ls64.s` | `50445` | `armv8.7-a+ls64` | `c1b0f0a0d2eaf031...` |
| `fp381_w11_leaf_v80.s` | `58869` | `armv8-a` | `0e21070bb90ca3c9...` |
| `inv12_v76_1mul_tw_crt10_ls64.s` | `29510` | `armv8.7-a+ls64` | `8b435bb3f3242aaa...` |
| `ntt_v65_16x_tr8_u4_ls64.s` | `36794` | `armv8.7-a+ls64` | `c3662add639461d8...` |
| `ntt_v65_16x_v80.s` | `36230` | `armv8-a` | `b448ce711f1b9424...` |
| `ntt_v81_18x_loc_idft6_ls64.s` | `59404` | `armv8.7-a+ls64` | `4f20d50d9a6f692e...` |
| `ntt_w13_madd_v80.s` | `16649` | `armv8-a` | `49bab5b5745830f5...` |
| `r8_v65_16x_ct_bar_u4_ls64.s` | `49829` | `armv8.7-a+ls64` | `d692c3c48dacd149...` |
| `r8_v65_16x_ct_nobar_u4_ls64.s` | `48329` | `armv8.7-a+ls64` | `f6221531c4db98fa...` |
| `r8_v65_16x_gs_u4_ls64.s` | `49755` | `armv8.7-a+ls64` | `e92c99e85c6b0901...` |
| `r8_v65_16x_untw_u2_ls64.s` | `32547` | `armv8.7-a+ls64` | `aca2556959357559...` |
| `r8_v69_16x_ct_nobar_m_u4_ls64.s` | `48359` | `armv8.7-a+ls64` | `83107f8d81eb7e24...` |

## 8. Verification Commands

```bash
echo '{"quick": true, "mode": "default"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
echo '{"quick": true, "mode": "kernels"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
echo '{"quick": false, "mode": "verify"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
```
