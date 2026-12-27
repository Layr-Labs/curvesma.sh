# BLS12-381 `bls-v104-w43` Proof & Audit Certificate (bls12-381-g1-ecdlp)

- **Author:** `Oli Freuler` (`odinfree`) | **Track:** `bls12-381-g1-ecdlp` (`C_ref = 2000`, `scoring_n = 1048576`)
- **Declared Claim:** **`<= 2^86.839476`** units (`86839476/1000000`, `CLAIM_RESERVE_NUM = 0`, `-13.193 mbit` vs direct parent W42 `86.852669`, `-45.123 mbit` vs W40 `86.884599`, `total_bytes=915323`)
- **RAM & Preproc:** `P = 2^31`, node `2^63.991886 B` (`15.9103 EiB < 16.0 EiB`; `TAB3_B156`, `CRT10` `960 B`, `RED384-7x50+T49`, `48b-L5`, `L2C-48b-Fused-T7`, `4 GiB` Pure-R8/R4x4x4 scratch; padded twiddle pairs `<= W40 billed` and unpadded `<= W40 unpadded` on every array, strictly fewer total pairs), global `2^94.991886 B` (`<= 2^100 B`), preproc `2^78.555177 units`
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

**Theorem 3 (W43 `R8_12BF` 12-Butterfly Radix-8 CT, Fused 6-bit In-Reg `R4x4x4_bot`, Fused-Shoup R4 `inv12` & Unrolled `eval11`/`cyclo_sqr`).** `r8_v104_18x_12bf_ls64.s` (`37,755 B`, `28` `.globl` symbols, pure scalar ARMv8.7-A `+ls64`, `0` SIMD/NEON/FP/`x18`) decomposes every Radix-8 CT stage into 3 consecutive 2-slot `bf8` passes (`12` butterflies per `64e` block, `384` arith + `40` `ld64b`/`st64b` + `14` loop/twiddle = `438 Ir/64e` nobar, `455 Ir/64e` bar, exact `2.000 arith/bit` and `1.0q/bit` interval growth with sign vector `S_R8_12BF = (+1,+1,+1,+1,-1,-1,-1,-1)`). `r4x4x4_v104_18x_bot_ls64.s` (`25,438 B`, `7` `.globl` symbols) fuses the bottom 6 bits (`64e`) into a single pass of 1 top R4 + 4 contiguous 16e in-register R4x4 tiles (`863.5..935.5 Ir/64e`, zero scratch spills; Seam C `S_R8_12BF` cancellation for `bp2b`/`ip2b` and `_pos` clean `+1` for `ip1` into `idft6_tw8`). Twiddle memory uses `<= W40 billed` padded pairs on every array (strictly fewer on `ip1`: `283,208 < 299,592` (`-16,384`), `bp2b`: `35,400 < 37,448` (`-2,048`), `ip2b`: `4,424 < 4,680` (`-256`), and `-8` on untwisted `bo1_u`/`bp1_u`/`io2`) and `<= W40 unpadded` pairs on every array (`ip1`: `262,143 == 262,143`, `bp2b`: `32,767 == 32,767`, `ip2b`: `4,095 == 4,095`, `-7` on `bo1_u`/`bp1_u`/`io2`), giving strictly fewer total pairs than both W40 billed and W40 unpadded actuals at 0 extra RAM. `inv12_v101_w38_ls64.s` (`29,089 B`) upgrades `inv12` to Fused-Shoup R4 (`887.5 Ir/96e`, `pro = 40`, `-0.717 mbit`). GAS `.macro` unrolling upgrades `fp381_eval11_v101_ls64.s` (`46,956 B`, `10,935/11,991 Ir`, verbatim Farkas `exact_global_2op_max = 348` across all sign branches, live-witnessed by `v_174`) and `fp381_v101_red_kum_ls64.s` (`35,967 B`, `cyclo_sqr` `4,789/5,816 Ir`, `-2.669 mbit` combined). All W40 locks remain intact (`cmq10_v97_w30_ls64.s` `2,250 Ir` + `m5 = 7.998378*p`, `94/94` corner kernels, `step_r4_untw_bar3` MINOR-1 fixed, live Seam D `4096`-pt `R8U->R8_12BF->R4x4x4` bit-exact DFT across all 10 CRT primes in full mode).

## 4. `H-SC(399/400)` 88-curve `L24` Calibration (`N = 25,887,180`, `triv_55_ok=60/60`)

- `eta = 399/400` enters ONLY `E[M]`; `p_run_lb >= 0.999320169`, `p_succ_lb >= 0.390000001`, `K_gate` invariant across `eta in {0/1, 399/400, 1/1}`.
- **Sensitivities:** `eta=0.995` (`86.840682`), `eta=0.996` (`86.840199`), `eta=0.9975` (`86.839476`), `eta=1.000` (`86.838273`), `no_ls64 = 87.367197`, `zero_hsc_uncond = 88.439526`.
- **Honest `no_ls64` Disclosure:** Cold ARMv8.0 fallback `fp381_w11_leaf_v80.s` (`0 ld64b/st64b`) is unchanged from W40 (`43,828 B`, `V80_PROF.ir_fp12_mul_red8 = 16,585`, `no_ls64 = 87.367197`; `0.000` primary impact).

## 5. Track W43 (`bls-v104-w43`) Cuts & Hybrid Schedule (`m_blocks = 256`)

- **W43 Cuts (`-13.193 mbit` vs W42, `-45.123 mbit` vs W40, 0 extra RAM, 0 underbill):** `R8_12BF` (`nobar` `56105/32`, `bar` `58281/32`, `neg` `28053/16` / `29141/16`, `nv64` `28067/16` / `29155/16`, `m32` `56143/32` / `58319/32`, `nv8` `7047/4` / `7319/4`, `exit` `30101/16` / `31189/16`, `pro = 41/43`) + `R4x4x4_bot` (`ppp` `1727/2`, `bpp` `3583/4`, `pbp` `1795/2`, `ppb` `1807/2`, `_pos` `3711/4` / `1859/2` / `1871/2`, `pro = 29`) (`-9.807 mbit`); unrolled `eval11` (`10,935/11,991`) & `cyclo_sqr` (`4,789/5,816`) (`-2.669 mbit`); Fused-Shoup R4 `inv12` (`1775/2`, `pro = 40`, `-0.717 mbit`).
- **W43 Joint-DP (`c = [238,226,222,220,187,180,177,166,165,163]`):** `B=144`, `U=30`, `id6_nb=10/10`, `min_margin = 0.4633q >= 0.40q`.

## 6. Breakdown & Key Ablations

| Bucket | Share (%) | Expected Ir |
| --- | ---: | ---: |
| `inv_ntt` | `50.250%` | `139139888768416992843808910527` |
| `fwd_ntt` | `30.735%` | `85103032022356026471499474513` |
| `fwd_leaf` | `15.297%` | `42357048694320347380180547179` |
| `crt10_tab5` | `2.290%` | `6342113884735119099171859680` |
| `shard_route` | `0.251%` | `694808833832740420428133078` |
| `bpc_route` | `0.688%` | `1904790393296848035629325966` |
| `chain_hash` | `0.275%` | `761690523920997786639510141` |
| `preproc` | `0.195%` | `539214005848619979462501858` |
| `prologues` | `0.019%` | `53510083237750412497227561` |
| `aux_stream` | `0.000%` | `20971520000` |

| Key Variant / Ablation | Claim | Delta (mbit) |
| --- | ---: | ---: |
| `v81_eta0996_w28_prior` | `86.840199` | `+0.723` |
| `v81_eta100_ideal` | `86.838273` | `-1.203` |
| `v81_no_ls64_armv80_0ls64` | `87.367197` | `+527.721` |
| `v81_zero_hsc_uncond` | `88.439526` | `+1600.050` |
| `abl_no_w43_r8_12bf_r444_leaf_inv12_w42_ref` | `86.852669` | `+13.193` |
| `abl_no_w43_leaf_eval11_cyclo` | `86.842145` | `+2.669` |
| `abl_no_w43_inv12_r4fuse` | `86.840193` | `+0.717` |
| `abl_no_w42_hybrid_r4_w40_r8` | `86.884452` | `+44.976` |
| `abl_no_w40_leaf_cmq_ntt` | `86.843298` | `+3.822` |
| `abl_no_w38_fwd_leaf_and_ntt` | `86.888048` | `+48.572` |
| `abl_no_w36_sign_absorbed_9f` | `86.916411` | `+76.935` |
| `abl_no_w35_fused_shoup_bf` | `87.035450` | `+195.974` |

## 7. Assembly Manifest (`18` `.s` Files, Dual-Target `clang -Werror` & `ld -r` PASS)

| File | Bytes | Arch | SHA-256 (prefix) |
| --- | ---: | ---: | ---: |
| `aux_v98_tracka_ls64.s` | `36188` | `armv8.7-a+ls64` | `211208e26a791a7c...` |
| `cmq10_v97_w30_ls64.s` | `38921` | `armv8.7-a+ls64` | `cae2c131a9d99499...` |
| `crt10_tab5_v91_ls64.s` | `32758` | `armv8.7-a+ls64` | `04c49eea0196f4dd...` |
| `crt10_tab5_v91_v80.s` | `14674` | `armv8-a` | `b10641599240ca59...` |
| `dft12_v101_w38_ls64.s` | `43765` | `armv8.7-a+ls64` | `9bc6c70ae14618a2...` |
| `dft6_fold36_v101_w38_ls64.s` | `28979` | `armv8.7-a+ls64` | `61ab5d847aad0322...` |
| `fp381_eval11_v101_ls64.s` | `46956` | `armv8.7-a+ls64` | `45b424a2ef0c5184...` |
| `fp381_v101_red_kum_ls64.s` | `35967` | `armv8.7-a+ls64` | `cdcbd04a1281192b...` |
| `fp381_w11_leaf_v80.s` | `43828` | `armv8-a` | `3f22d1a446cf38a3...` |
| `idft6_v100_w36_nobar_x0_ls64.s` | `22014` | `armv8.7-a+ls64` | `ade6bb3f852e68f5...` |
| `inv12_v101_w38_ls64.s` | `29089` | `armv8.7-a+ls64` | `e54376d3dace0e25...` |
| `ntt_v100_w36_pw_idft6_bar2_ls64.s` | `49409` | `armv8.7-a+ls64` | `23ecfe91f8c9f4d4...` |
| `ntt_v65_16x_v80.s` | `33614` | `armv8-a` | `8c592f14aa7b2780...` |
| `ntt_w13_madd_v80.s` | `15719` | `armv8-a` | `c818f80a907c9a93...` |
| `r4x4x4_v104_18x_bot_ls64.s` | `25438` | `armv8.7-a+ls64` | `e7aaf73d223a775c...` |
| `r8_v101_18x_untw_bar_u1_ls64.s` | `9396` | `armv8.7-a+ls64` | `4e54f2c800da2149...` |
| `r8_v101_18x_untw_u4_ls64.s` | `6967` | `armv8.7-a+ls64` | `ec57e9aa72452f56...` |
| `r8_v104_18x_12bf_ls64.s` | `37755` | `armv8.7-a+ls64` | `7055a24e4d813b5d...` |

## 8. Verification

```bash
echo '{"quick": true, "mode": "default"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
echo '{"quick": false, "mode": "verify"}' | PYTHONDONTWRITEBYTECODE=1 python3 -I -B evidence.py
```
