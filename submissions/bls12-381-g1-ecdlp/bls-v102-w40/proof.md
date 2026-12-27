# BLS12-381 `bls-v102-w40` Proof & Audit Certificate (bls12-381-g1-ecdlp)

- **Author:** `Oli Freuler` (`odinfree`) | **Track:** `bls12-381-g1-ecdlp` (`C_ref = 2000`, `scoring_n = 1048576`)
- **Declared Claim:** **`<= 2^86.884599`** units (`86884599/1000000`, `CLAIM_RESERVE_NUM = 0`, `-2.492 mbit` vs direct parent W38 `86.887091`, `total_bytes=1009461`)
- **RAM & Preproc:** `P = 2^31`, node `2^63.991886 B` (`15.9103 EiB < 16.0 EiB`; `TAB3_B156`, `CRT10` `960 B`, `RED384-7x50+T49`, `48b-L5`, `L2C-48b-Fused-T7`, `4 GiB` Pure-R8 scratch + `8`-pair F26O `tw_refresh_1p`), global `2^94.991886 B` (`<= 2^100 B`), preproc `2^78.558973 units`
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

**Theorem 3 (W40 Exact-Farkas `eval11`, `cmq10`, Sign-Absorbed `bp2b`, Fused-Odd `idft6` & `L1d+extr` `r8`).** `fp381_eval11_v101_ls64.s` (`11,092/12,108 Ir`, `-27/-26 Ir`, `-439 B`) uses `-e2/-o2` sign-symmetry, `mr13`, `tbz`-first sign correction, and `L2/L6/L20/L31/L38-43` reuse; exact arbitrary-precision integer Farkas certificates (`856` pruned, `0` uncertified) prove `max weight(v) <= 174` over ALL `v in [0,M0]^12` (exact global max `10,744 + 348 = 11,092 Ir` / `12,108 Ir`, live-witnessed by `v_174`). `cmq10_v97_w30_ls64.s` (`2,250 Ir`, `-42 Ir`) skips `T_top` on `m5` via `8p` (`[p_tab+448]`, `8p+m3-m5 in [8, 9p+2^372)`). `bp2b_sa_bar` (`485`, `-8`) & `bp2b_sa_nobar{,_m}` (`470`, `-8`) emit `S_BP2B_SA` (Seam C + `ip2a_ct_stage0_neg_frac=1/8`); `ip1_ct_bot` keeps `+1`-sign `bp2b_nomov_bar` (`494`, Seam B). Fused-odd `idft6_tw8` (`773/739`, s1/s2 `-23`) unlocks `c=220` `id6_nb=1` (`7/10`, `min_margin=0.4550q`). `r8_ct` adds `L1d b.lo` + `extr #1` (`-2.50 hdr/grp`, `pro<=68/59`).

## 4. `H-SC(399/400)` 88-curve `L24` Calibration (`N = 25,887,180`, `triv_55_ok=60/60`)

- `eta = 399/400` enters ONLY `E[M]`; `p_run_lb >= 0.999320169`, `p_succ_lb >= 0.390000001`, `K_gate` invariant across `eta in {0/1, 399/400, 1/1}`.
- **Sensitivities:** `eta=0.995` (`86.885807`), `eta=0.996` (`86.885323`), `eta=0.9975` (`86.884599`), `eta=1.000` (`86.883394`), `no_ls64 = 87.367197`, `zero_hsc_uncond = 88.484484`.
- **Honest `no_ls64` Disclosure:** Cold ARMv8.0 fallback `fp381_w11_leaf_v80.s` (`0 ld64b/st64b`) was compacted `-15,019 B` (`58,847 -> 43,828 B`), raising `V80_PROF.ir_fp12_mul_red8` `14,688 -> 16,585` (`+1,897 V80 Ir`, `+0.015` bits on `no_ls64` ONLY; `0.000` primary impact).

## 5. Track W40 (`bls-v102-w40`) Cuts & Schedule (`m_blocks = 256`)

- **W40 Cuts (`-2.492 mbit`, 0 extra RAM, 0 underbill):** `eval11` (`11,092/12,108`), `cmq10` (`2,250`), `bp2b_sa` (`485/470`, `pro=29/26`), `idft6` (`773/739`, `283/266`, `335/318`, `id6_nb=7/10`), `r8_ct_nobar` (`466993/256`, `pro=68`), `r8_ct_bar` (`484363/256`, `pro=59`).
- **26-Stage Joint-DP (`c = [238,226,222,220,187,180,177,166,165,163]`):** `B=149 (73B+76b)`, `U=30`, `id6_nb=7/10`, `min_margin = 0.4550q >= 0.40q`.

## 6. Breakdown & Key Ablations

| Bucket | Share (%) | Expected Ir |
| --- | ---: | ---: |
| `inv_ntt` | `50.413%` | `144026089489326671815794302631` |
| `fwd_ntt` | `30.960%` | `88450909434641502645435268174` |
| `fwd_leaf` | `15.004%` | `42866747368481566675511783505` |
| `crt10_tab5` | `2.220%` | `6342113884735119099171859680` |
| `shard_route` | `0.243%` | `694808833832740420428133078` |
| `bpc_route` | `0.667%` | `1904790393296848035629325966` |
| `chain_hash` | `0.267%` | `761690523920997786639510141` |
| `preproc` | `0.190%` | `542405705230294457704656032` |
| `prologues` | `0.036%` | `103862249531154228739185668` |
| `aux_stream` | `0.000%` | `20971520000` |

| Key Variant / Ablation | Claim | Delta (mbit) |
| --- | ---: | ---: |
| `v81_eta0996_w28_prior` | `86.885323` | `+0.724` |
| `v81_eta100_ideal` | `86.883394` | `-1.205` |
| `v81_no_ls64_armv80_0ls64` | `87.367197` | `+482.598` |
| `v81_zero_hsc_uncond` | `88.484484` | `+1599.885` |
| `abl_no_w40_leaf_cmq_ntt` | `86.887015` | `+2.416` |
| `abl_no_w38_fwd_leaf_and_ntt` | `86.888330` | `+3.731` |
| `abl_no_w36_sign_absorbed_9f` | `86.919081` | `+34.482` |
| `abl_no_w35_fused_shoup_bf` | `87.037908` | `+153.309` |
| `abl_no_w31_pure_silicon_cuts` | `86.998276` | `+113.677` |
| `abl_no_v93_eval11_crt10_inv12` | `86.893535` | `+8.936` |

## 7. Assembly Manifest (`18` `.s` Files, Dual-Target `clang -Werror` & `ld -r` PASS)

| File | Bytes | Arch | SHA-256 (prefix) |
| --- | ---: | ---: | ---: |
| `aux_v98_tracka_ls64.s` | `36188` | `armv8.7-a+ls64` | `211208e26a791a7c...` |
| `cmq10_v97_w30_ls64.s` | `38921` | `armv8.7-a+ls64` | `cae2c131a9d99499...` |
| `crt10_tab5_v91_ls64.s` | `32758` | `armv8.7-a+ls64` | `04c49eea0196f4dd...` |
| `crt10_tab5_v91_v80.s` | `14674` | `armv8-a` | `b10641599240ca59...` |
| `dft12_v101_w38_ls64.s` | `43765` | `armv8.7-a+ls64` | `9bc6c70ae14618a2...` |
| `dft6_fold36_v101_w38_ls64.s` | `28979` | `armv8.7-a+ls64` | `61ab5d847aad0322...` |
| `fp381_eval11_v101_ls64.s` | `64386` | `armv8.7-a+ls64` | `b2102a46fbdbde5b...` |
| `fp381_v101_red_kum_ls64.s` | `36049` | `armv8.7-a+ls64` | `9b5db2ba6a29ae50...` |
| `fp381_w11_leaf_v80.s` | `43828` | `armv8-a` | `3f22d1a446cf38a3...` |
| `idft6_v100_w36_nobar_x0_ls64.s` | `22014` | `armv8.7-a+ls64` | `ade6bb3f852e68f5...` |
| `inv12_v101_w38_ls64.s` | `39325` | `armv8.7-a+ls64` | `e98bac5025f8608e...` |
| `ntt_v100_w36_pw_idft6_bar2_ls64.s` | `49409` | `armv8.7-a+ls64` | `23ecfe91f8c9f4d4...` |
| `ntt_v65_16x_v80.s` | `33614` | `armv8-a` | `8c592f14aa7b2780...` |
| `ntt_w13_madd_v80.s` | `15719` | `armv8-a` | `c818f80a907c9a93...` |
| `r8_v101_18x_ct_bar_u4_ls64.s` | `54647` | `armv8.7-a+ls64` | `e608b6a0e8e1925f...` |
| `r8_v101_18x_ct_nobar_u4_ls64.s` | `53116` | `armv8.7-a+ls64` | `2fa38bbbb6394a13...` |
| `r8_v101_18x_untw_bar_u1_ls64.s` | `55492` | `armv8.7-a+ls64` | `87f438bb7d29dab2...` |
| `r8_v101_18x_untw_u4_ls64.s` | `24910` | `armv8.7-a+ls64` | `007237f04a6cb163...` |

## 8. Verification

```bash
echo '{"quick": true, "mode": "default"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
echo '{"quick": false, "mode": "verify"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
```
