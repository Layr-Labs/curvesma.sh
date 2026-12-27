# BLS12-381 `bls-v101-w38` Proof & Audit Certificate (bls12-381-g1-ecdlp)

- **Author:** `Oli Freuler` (`odinfree`) | **Track:** `bls12-381-g1-ecdlp` (`C_ref = 2000`, `scoring_n = 1048576`)
- **Declared Claim:** **`<= 2^86.887091`** units (`86887091/1000000`, `CLAIM_RESERVE_NUM = 0`, `-2.396 mbit` vs `bls-v100-w36` `86.889487`, `total_bytes=1008131`)
- **RAM & Preproc:** `P = 2^31`, node `2^63.991886 B` (`15.9103 EiB < 16.0 EiB`; `TAB3_B156`, `CRT10` `960 B`, `RED384-7x50+T49`, `48b-L5`, `L2C-48b-Fused-T7`, `4 GiB` Pure-R8 scratch + `8`-pair F26O `tw_refresh_1p`), global `2^94.991886 B` (`<= 2^100 B`), preproc `2^78.559625 units`
- **Unconditional Gate (`FIX-U`):** `p_run_lb >= 0.999320169`, `p_gate_lb >= 0.390265315`, `p_succ_lb >= 0.390000001 > 0.39` (`K_gate = 0x63e86d7ddd685e90dd307b101021a8b0`, `VERIFY_CAP = 18*2^27`; `H-SC` excluded from `p_run_lb`/`p_succ_lb`/`K_gate`)

## 1. Challenge Reduction

Given `G_1`, target `T = [s] G_1` (`1 <= s < r`), and auxiliary powers `A_i = [s^{i+1}] G_1` (`i = 0..n-1`, `n = 1,048,576`), recover canonical 32-byte `s` under `W(n)` (`aux_stream = n * 20,000 = 20,971,520,000 Ir` streaming scan of `A_1..A_n` via `wire_codec.py`, `< 64 KiB` RAM). Reject `T = O_{G_1}`, off-curve, cofactor, and duplicate-key inputs. Transfer via `g = e(G_1, G_2)`, `z = e(T, G_2) = g^s`, solve `g^s = z` in `G_T` (`1 <= s < r`), and verify `[s] G_1 == T` (`ir_setup_val_final = 200,000,000 Ir`). Normalized by `C_ref = 2,000` (`+3.321928` bits vs FAPI).

## 2. DAG `L24`, Comb & Exact RAM

- **DAG `L24` (`M_g1 = 33`, `M_max = 47`):** Roots `V_0 = g^{a0} z^{b0}`, `V_1 = g^{a1} z^{b1}`; `scaled_4set_dups == 0`, `scaled_3set_dups == 0`, exact `55` `mu_6` collisions billed; `eF = 6.5856`, `eConj = 2.2387`, `eM = 10.3060`.
- **Chain-Hash:** `_chain_hash_probe_insert_v94_tracka_asm` (`61.0 Ir/4e`, `pro = 40`, `walk = 5`): `Pr[bkt(u) == bkt(v)] <= 258 / (128 * 2^57)`.
- **Node RAM (`15.9103 EiB`):** `TAB3_B156 = 4644337115987968 B`, `CRT10 = 960 B`, `L2C = 0.2500 EiB`, `L5 = 0.3750 EiB`, `RED384-7x50+T49 = 0.4688 EiB`, `Pure-R8 = 4 GiB`.

## 3. Theorems: `2x sig2` Hinge-Q2 (`G = W/32`), Simple Tabulation & `CRT10-FRAC256`

**Theorem 1 (Hinge-Q2, Zero-Half-p).** Run-wide DC shift (`unique_shifts == 1`, `max_d_ulp <= 18`) with Zero-Half-p `|xc| < (BLS_P + 2^336)/2` yields `E[(X_1 - X_2)^2] <= 4 * d * (BLS_P + 2^336)^2 * 2^384 / (144 * Pi_10^2)` (2x sig2). At `b_key = 156`, `W = 2^36`, `G = W/32`, `G_eff = G - 18`, `TV <= 2^-156`, `c = [238,226,222,220,187,180,177,166,165,163]`, `P_LSH_SURV = 529/530`.

**Theorem 2 (Simple Tabulation 4th Moment).** `E[(sum_x Z_x - mu)^4] = E[X_c^4] <= mu + 3^c * mu^2`.

**Theorem 3 (W38 Leaf Fusion, Duff-u4/u2 F26O, Zero-Neg `bp2b` & Single-Sourced Prologues).** `fp381_eval11_v101_ls64.s` (`11,119 Ir`, `-55 Ir`) fuses mod-`xi` into in-register `RED384-7x50+T49` + fused `c1`; `fp381_v101_red_kum_ls64.s` (`4,856 Ir`, `-25 Ir`, `-20.2 KB`) uses `x5`-split `RED384-7x50` + 6-limb `3x +- 2a` + `2ab`-first `L26`; Duff-`u4/u2` eliminates `L3` tails in `r8_ct_{nobar,bar}` & `r8_ct_untw` with exact `pro_call`/`hdr_avg8` separation across `nv8`/`m32`/`nv64`/`>=256`; `bp2b` hoists `-mu` (`pro = 29` single-sourced) and folds sign-negation into `msub x1, x1, x23, xzr` (`493 bar`, `478 nobar`), preserving `min_margin = 0.4550q` and real `x19..x30` callee-saved canaries.

## 4. `H-SC(399/400)` 88-curve `L24` Calibration (`N = 25,887,180`, `triv_55_ok=60/60`)

- `eta = 399/400` enters ONLY `E[M]`; `p_run_lb >= 0.999320169`, `p_succ_lb >= 0.390000001`, `K_gate` invariant across `eta in {0/1, 399/400, 1/1}`.
- **Sensitivities:** `eta=0.995` (`86.888299`), `eta=0.996` (`86.887815`), `eta=0.9975` (`86.887091`), `eta=1.000` (`86.885886`), `no_ls64 = 87.347543`, `zero_hsc_uncond = 88.486942`.

## 5. Track W38 (`bls-v101-w38`) Cuts & Schedule (`m_blocks = 256`)

- **W38 Verified Cuts (`-2.396 mbit`, zero extra RAM, zero prologue/hdr underbill):** `fp381_eval11` (`11,119 Ir`, `-55`), `fp381_red_kum` (`4,856 Ir`, `-25`, `-20.2 KB`), `r8_ct_nobar` (`1824.230 >=256 / 1825.672 nv64 / 1827.594 m32 / 1839.125 nv8 / 1826.484 neg1`), `r8_ct_bar` (`1892.082 >=256 / 1893.078 nv64 / 1894.406 m32 / 1902.375 nv8 / 1894.359 neg1`), `bp2b_bar` (`493`, `pro=29`), `bp2b_nobar{,_m}` (`478`, `pro=26`), `dft6_3in/4in` (`601/323`), `r8_ct_untw` (`661.5`).
- **26-Stage Joint-DP (`c = [238,226,222,220,187,180,177,166,165,163]`):** `B=148 (71B+77b)`, `U=30`, `id6_nb=6/10`, `min_margin = 0.4550q >= 0.40q`.

## 6. Breakdown & Key Ablations

| Bucket | Share (%) | Expected Ir |
| --- | ---: | ---: |
| `inv_ntt` | `50.409%` | `144262943677477341228364258213` |
| `fwd_ntt` | `30.934%` | `88529433255707522055735320422` |
| `fwd_leaf` | `15.040%` | `43041954014803654891529390163` |
| `crt10_tab5` | `2.216%` | `6342113884735119099171859680` |
| `shard_route` | `0.243%` | `694808833832740420428133078` |
| `bpc_route` | `0.666%` | `1904790393296848035629325966` |
| `chain_hash` | `0.266%` | `761690523920997786639510141` |
| `preproc` | `0.190%` | `542954596206760769249485094` |
| `prologues` | `0.037%` | `106661657211628352061115485` |
| `aux_stream` | `0.000%` | `20971520000` |

| Key Variant / Ablation | Claim | Delta (mbit) |
| --- | ---: | ---: |
| `v81_eta0996_w28_prior` | `86.887815` | `+0.724` |
| `v81_eta100_ideal` | `86.885886` | `-1.205` |
| `v81_no_ls64_armv80_0ls64` | `87.347543` | `+460.452` |
| `v81_zero_hsc_uncond` | `88.486942` | `+1599.851` |
| `abl_no_w38_fwd_leaf_and_ntt` | `86.889489` | `+2.398` |
| `abl_no_w36_sign_absorbed_9f` | `86.920038` | `+32.947` |
| `abl_no_w35_fused_shoup_bf` | `87.038788` | `+151.697` |
| `abl_no_w31_pure_silicon_cuts` | `87.000997` | `+113.906` |
| `abl_no_v93_eval11_crt10_inv12` | `86.895628` | `+8.537` |
| `abl_no_w28_x17_idft6_ld64b` | `86.889165` | `+2.074` |

## 7. Assembly Manifest (`18` `.s` Files, Dual-Target `clang -Werror` & `ld -r` PASS)

| File | Bytes | Arch | SHA-256 (prefix) |
| --- | ---: | ---: | ---: |
| `aux_v98_tracka_ls64.s` | `36188` | `armv8.7-a+ls64` | `211208e26a791a7c...` |
| `cmq10_v97_w30_ls64.s` | `39502` | `armv8.7-a+ls64` | `076dfd10b984e370...` |
| `crt10_tab5_v91_ls64.s` | `32758` | `armv8.7-a+ls64` | `04c49eea0196f4dd...` |
| `crt10_tab5_v91_v80.s` | `14674` | `armv8-a` | `b10641599240ca59...` |
| `dft12_v101_w38_ls64.s` | `32467` | `armv8.7-a+ls64` | `b567cbe6282348aa...` |
| `dft6_fold36_v101_w38_ls64.s` | `28979` | `armv8.7-a+ls64` | `61ab5d847aad0322...` |
| `fp381_eval11_v101_ls64.s` | `64825` | `armv8.7-a+ls64` | `0d5b8a9cd2577d65...` |
| `fp381_v101_red_kum_ls64.s` | `36049` | `armv8.7-a+ls64` | `9b5db2ba6a29ae50...` |
| `fp381_w11_leaf_v80.s` | `58847` | `armv8-a` | `1764bd57a654cd4f...` |
| `idft6_v100_w36_nobar_x0_ls64.s` | `21609` | `armv8.7-a+ls64` | `90fc1d7a51b2d674...` |
| `inv12_v101_w38_ls64.s` | `39644` | `armv8.7-a+ls64` | `931f60c3d18e2e66...` |
| `ntt_v100_w36_pw_idft6_bar2_ls64.s` | `49022` | `armv8.7-a+ls64` | `bc5910c3fb280fd2...` |
| `ntt_v65_16x_v80.s` | `33614` | `armv8-a` | `8c592f14aa7b2780...` |
| `ntt_w13_madd_v80.s` | `15719` | `armv8-a` | `c818f80a907c9a93...` |
| `r8_v101_18x_ct_bar_u4_ls64.s` | `54826` | `armv8.7-a+ls64` | `e5a1372068199564...` |
| `r8_v101_18x_ct_nobar_u4_ls64.s` | `53264` | `armv8.7-a+ls64` | `bf3da0bc0c542009...` |
| `r8_v101_18x_untw_bar_u1_ls64.s` | `55492` | `armv8.7-a+ls64` | `87f438bb7d29dab2...` |
| `r8_v101_18x_untw_u4_ls64.s` | `24910` | `armv8.7-a+ls64` | `007237f04a6cb163...` |

## 8. Verification

```bash
echo '{"quick": true, "mode": "default"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
echo '{"quick": false, "mode": "verify"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
```
