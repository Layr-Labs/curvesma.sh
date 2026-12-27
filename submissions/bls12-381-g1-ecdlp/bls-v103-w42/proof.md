# BLS12-381 `bls-v103-w42` Proof & Audit Certificate (bls12-381-g1-ecdlp)

- **Author:** `Oli Freuler` (`odinfree`) | **Track:** `bls12-381-g1-ecdlp` (`C_ref = 2000`, `scoring_n = 1048576`)
- **Declared Claim:** **`<= 2^86.852669`** units (`86852669/1000000`, `CLAIM_RESERVE_NUM = 0`, `-31.930 mbit` vs direct parent W40 `86.884599`, `total_bytes=933896`)
- **RAM & Preproc:** `P = 2^31`, node `2^63.991886 B` (`15.9103 EiB < 16.0 EiB`; `TAB3_B156`, `CRT10` `960 B`, `RED384-7x50+T49`, `48b-L5`, `L2C-48b-Fused-T7`, `4 GiB` Pure-R8/R4 scratch + strictly fewer twiddle pairs than W40), global `2^94.991886 B` (`<= 2^100 B`), preproc `2^78.558973 units`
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

**Theorem 3 (W42 Hybrid Radix-4/Radix-8 Fused-Shoup CT, In-Reg Radix-4x4 & W40 Soundness Locks).** `r4_v103_18x_ct_ls64.s` (`33,927 B`, `18` symbols, pure scalar ARMv8.7-A `+ls64`, `0` SIMD/NEON/FP/`x18`) implements sign-absorbing Radix-4 Fused-Shoup CT (`S_R4 = (+1,+1,-1,-1)`, `0` inner-loop `ldp`, `146/162 Ir/32e` = `2.281 Ir/e/bit` vs Radix-8 F26O `2.370 Ir/e/bit`, `-4.0%` arithmetic/bit), untwisted `r4_ct_untw_bar3` (`1170 Ir/256e`), and In-Reg Contiguous Radix-4x4 (`r4x4_bot`: `16e` in `x0..x15`, `64B`-aligned `256 B/tile` `ld64b` twiddle stream, `0 mov`, `574/608/614 Ir/64e` for Seam C `S_R4` cancellation and `640/646 Ir/64e` clean `+1` for Seam B into `idft6_tw8`). Tighter Radix-4 interval growth unlocks `id6_nb = 10/10` primes (up from `7/10` in W40) with `B = 143` and `min_margin = 0.4769q >= 0.40q`, while using strictly fewer twiddle pairs than W40 (`ip1`: `278,527 < 299,592`; `bp2b`: `34,816 < 37,448`; `ip2b`: `4,351 < 4,680`). Lossless GAS `.macro`/`.endm` compaction (expanded & audited by `arm64_emu.py`) shrinks the 4 hot R8 `.s` files by `-142,922 B` while upgrading them to `u16` unrolling and adding native `_r4in_u16` (`0xCCCC`, `ip2a_ct_stage0_neg_frac = 1/2`) entries. All W40 locks remain untouched: `fp381_eval11_v101_ls64.s` (`11,092/12,108 Ir`, `856`-cert exact integer Farkas proof over `[0,M0]^12`, live-witnessed by `v_174`), `cmq10_v97_w30_ls64.s` (`2,250 Ir`, `m5 = 7.998378*p`), and live Seam D (`2048`-pt `R8->R4->R4->R4x4` bit-exact DFT).

## 4. `H-SC(399/400)` 88-curve `L24` Calibration (`N = 25,887,180`, `triv_55_ok=60/60`)

- `eta = 399/400` enters ONLY `E[M]`; `p_run_lb >= 0.999320169`, `p_succ_lb >= 0.390000001`, `K_gate` invariant across `eta in {0/1, 399/400, 1/1}`.
- **Sensitivities:** `eta=0.995` (`86.853874`), `eta=0.996` (`86.853391`), `eta=0.9975` (`86.852669`), `eta=1.000` (`86.851467`), `no_ls64 = 87.367197`, `zero_hsc_uncond = 88.452341`.
- **Honest `no_ls64` Disclosure:** Cold ARMv8.0 fallback `fp381_w11_leaf_v80.s` (`0 ld64b/st64b`) is unchanged from W40 (`43,828 B`, `V80_PROF.ir_fp12_mul_red8 = 16,585`, `no_ls64 = 87.367197`; `0.000` primary impact).

## 5. Track W42 (`bls-v103-w42`) Cuts & Hybrid Schedule (`m_blocks = 256`)

- **W42 Cuts (`-31.930 mbit`, 0 extra RAM, 0 underbill):** Hybrid R4/R8 CT (`r4_ct_nobar` `18721/16`, `r4_ct_bar` `5193/4`, `nv32` `4693/4` / `1302`, `nv8` `9427/8` / `10475/8`, `nv2` `2417/8` / `2697/8`, `pro<=59/64`), `r4_ct_untw_bar3` (`1170`, `pro=40`), In-Reg `r4x4_bot` (`574/608/614/640/646`, `pro=27`), `u16` compacted R8 (`nobar` `233113/128`, `bar` `241799/128`, `exit` `120899/64` / `124997/64`, `untw` `5283/8`).
- **Hybrid R4/R8 Joint-DP (`c = [238,226,222,220,187,180,177,166,165,163]`):** `B=143`, `U=30`, `id6_nb=10/10`, `min_margin = 0.4769q >= 0.40q`.

## 6. Breakdown & Key Ablations

| Bucket | Share (%) | Expected Ir |
| --- | ---: | ---: |
| `inv_ntt` | `50.152%` | `140143707927775937113422578759` |
| `fwd_ntt` | `30.799%` | `86064578989613389323630900706` |
| `fwd_leaf` | `15.340%` | `42866747368481566675511783505` |
| `crt10_tab5` | `2.270%` | `6342113884735119099171859680` |
| `shard_route` | `0.249%` | `694808833832740420428133078` |
| `bpc_route` | `0.682%` | `1904790393296848035629325966` |
| `chain_hash` | `0.273%` | `761690523920997786639510141` |
| `preproc` | `0.194%` | `542405705230294457704656032` |
| `prologues` | `0.043%` | `118978775162909352412111424` |
| `aux_stream` | `0.000%` | `20971520000` |

| Key Variant / Ablation | Claim | Delta (mbit) |
| --- | ---: | ---: |
| `v81_eta0996_w28_prior` | `86.853391` | `+0.722` |
| `v81_eta100_ideal` | `86.851467` | `-1.202` |
| `v81_no_ls64_armv80_0ls64` | `87.367197` | `+514.528` |
| `v81_zero_hsc_uncond` | `88.452341` | `+1599.672` |
| `abl_no_w42_hybrid_r4_w40_r8` | `86.884599` | `+31.930` |
| `abl_no_w42_r8_u16_compaction` | `86.853038` | `+0.369` |
| `abl_no_w40_leaf_cmq_ntt` | `86.854341` | `+1.672` |
| `abl_no_w38_fwd_leaf_and_ntt` | `86.854553` | `+1.884` |
| `abl_no_w36_sign_absorbed_9f` | `86.859312` | `+6.643` |
| `abl_no_w35_fused_shoup_bf` | `86.877418` | `+24.749` |

## 7. Assembly Manifest (`19` `.s` Files, Dual-Target `clang -Werror` & `ld -r` PASS)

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
| `r4_v103_18x_ct_ls64.s` | `33927` | `armv8.7-a+ls64` | `2b878b4dfa9e8d54...` |
| `r8_v101_18x_ct_bar_u4_ls64.s` | `9793` | `armv8.7-a+ls64` | `b54ea36c46019f35...` |
| `r8_v101_18x_ct_nobar_u4_ls64.s` | `10175` | `armv8.7-a+ls64` | `42aecccb405f6907...` |
| `r8_v101_18x_untw_bar_u1_ls64.s` | `18308` | `armv8.7-a+ls64` | `8c9940975a569957...` |
| `r8_v101_18x_untw_u4_ls64.s` | `6967` | `armv8.7-a+ls64` | `ec57e9aa72452f56...` |

## 8. Verification

```bash
echo '{"quick": true, "mode": "default"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
echo '{"quick": false, "mode": "verify"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
```
